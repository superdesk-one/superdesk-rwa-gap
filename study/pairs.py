"""Can the gap between two perps of the same share be traded? Rules and results: README.md.
Usage: python3 fetch.py data && python3 pairs.py data [signals.csv]"""
import collections, csv, datetime as dt, json, statistics as st, sys
from itertools import combinations
from pathlib import Path
from zoneinfo import ZoneInfo

D = Path(sys.argv[1]); NY = ZoneInfo("America/New_York")
sys.path.insert(0, str(Path(__file__).parent))
from fetch import NAMES
VEN = ["xyz", "binance", "bybit", "bitget", "gate"]
FEE = {"xyz": .009, "binance": .05, "bybit": .055, "bitget": .06, "gate": .075}  # taker, base tier, % per fill
def fee(v, n): return .09 if (v, n) == ("xyz", "GOLD") else FEE[v]  # trade.xyz shares are in growth mode, gold is not
SLIP, OUT_AT, HOLD, STEP, MIN_USD = .02, .02, 192, 900_000, 1000
load = lambda f: json.loads((D / f).read_text())
fx = {r[0]: (r[1], r[2]) for r in load("usdcusdt.json")}

def series(n):
    out = {}
    for v in VEN:
        rows = load(f"{v}-{n}.json")
        k = 0 if v == "xyz" else 1
        out[v] = {t: ((o, c) if v == "xyz" else (o / fx[t][0], c / fx[t][1])) + (usd,) for t, o, c, usd in rows if t in fx and usd >= MIN_USD}
    return out

def is_open(t):
    d = dt.datetime.fromtimestamp(t / 1000, NY)
    return d.weekday() < 5 and dt.time(9, 30) <= d.time() < dt.time(16) and str(d.date()) not in ("2026-11-26", "2026-12-25")

ALL = {n: series(n) for n in NAMES}
FUND = {n: {v: load(f"fund_{v}-{n}.json") for v in ("xyz", "binance")} for n in NAMES}

def funding(n, v, side, a, b):  # % received (+) or paid (-) by the leg; venues without a served history count as 0
    return -side * 100 * sum(r for t, r in FUND[n].get(v, []) if a < t <= b)

def run(th, delay=True):
    trades = []
    for n in NAMES:
        S = ALL[n]
        for a, b in combinations(VEN, 2):
            A, B = S[a], S[b]
            ts = sorted(set(A) & set(B)); pos = None
            for t in ts:
                g = (A[t][1] / B[t][1] - 1) * 100
                nx = t + STEP
                if nx not in A or nx not in B: continue
                pa, pb = (A[nx][0], B[nx][0]) if delay else (A[t][1], B[t][1])
                if pos is None:
                    if abs(g) > th: pos = (1 if g > 0 else -1, pa, pb, nx, abs(g))
                else:
                    s, ea, eb, t0, g0 = pos
                    if s * g <= OUT_AT or (nx - t0) / STEP >= HOLD:
                        gross = s * ((ea - pa) / ea + (pb - eb) / eb) * 100
                        cost = 2 * (fee(a, n) + fee(b, n)) + 4 * SLIP
                        f = funding(n, a, -s, t0, nx) + funding(n, b, s, t0, nx)
                        trades.append(dict(n=n, a=a, b=b, t0=t0, t1=nx, g=g0, gross=gross, cost=cost, fund=f, net=gross - cost + f, open=is_open(t0)))
                        pos = None
    return trades

def show(tr, lab):
    if not tr: return print(lab, "no trades")
    net = [x["net"] for x in tr]
    wk = collections.defaultdict(float)
    for x in tr: wk[dt.datetime.fromtimestamp(x["t0"] / 1000, dt.UTC).isocalendar()[1]] += x["net"]
    print(f"{lab:34} n={len(tr):4} win={sum(x>0 for x in net)/len(net):.0%} median={st.median(net):+.3f}% mean={st.mean(net):+.3f}% gross med={st.median(x['gross'] for x in tr):+.2f} "
          f"hours med={st.median((x['t1']-x['t0'])/3.6e6 for x in tr):.1f} weeks+={sum(v>0 for v in wk.values())}/{len(wk)} worst={min(net):+.2f} best={max(net):+.2f}")

if __name__ == "__main__":
    print("== two perps: long the cheap one, short the dear one")
    for th in (.4, .6, 1.0):
        d = run(th); show(d, f"in at {th}% next open"); show(run(th, False), f"in at {th}% signal close")
        show([x for x in d if x["open"]], "   entry in NY hours"); show([x for x in d if not x["open"]], "   entry when NY closed")
        if th == .6:
            print("  by pair", {f"{a}-{b}": (len(y), round(st.median(y), 2)) for a, b in combinations(VEN, 2) if (y := [x["net"] for x in d if (x["a"], x["b"]) == (a, b)])})
            print("  by name", collections.Counter(x["n"] for x in d).most_common(20))
            for x in sorted(d, key=lambda x: -x["net"])[:4] + sorted(d, key=lambda x: x["net"])[:3]:
                print("  ", x["n"], x["a"], x["b"], dt.datetime.fromtimestamp(x["t0"]/1000, dt.UTC), {k: round(x[k], 2) for k in ("g", "gross", "fund", "net")}, f"{(x['t1']-x['t0'])/3.6e6:.1f}h")
    print("== cheapest venue at the signal against the average of the venues, one bar later, %")
    for lab, cond in (("NY open", True), ("NY closed", False)):
        save, spread, names = [], [], {}
        for n in NAMES:
            S, one = ALL[n], []
            for t in set.union(*map(set, S.values())):
                nx = t + STEP
                vs = [v for v in VEN if t in S[v] and nx in S[v]]
                if len(vs) < 3 or is_open(nx) != cond: continue
                best = min(vs, key=lambda v: S[v][t][1])
                one.append((st.mean(S[v][nx][0] for v in vs) / S[best][nx][0] - 1) * 100)
                spread.append((max(S[v][t][1] for v in vs) / min(S[v][t][1] for v in vs) - 1) * 100)
            save += one; names[n] = round(st.median(one), 3)
        q = st.quantiles(spread, n=100)
        print(f"{lab}: bars={len(save)} median saving={st.median(save):.3f} mean={st.mean(save):.3f} | dear/cheap spread median={q[49]:.3f} p95={q[94]:.3f} p99={q[98]:.3f}", names)
    if len(sys.argv) > 2:
        key = lambda x: (x["n"], x["a"], x["b"], x["t0"])
        seen = {key(x): x["net"] for x in run(.4, False)}
        with open(sys.argv[2], "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["entry_utc", "asset", "venue_1", "venue_2", "gap_pct", "hours", "net_filled_at_the_signal_pct", "net_filled_next_candle_pct"])
            for x in sorted(run(.4), key=lambda x: x["t0"]):
                w.writerow([dt.datetime.fromtimestamp(x["t0"] / 1000, dt.UTC).strftime("%Y-%m-%d %H:%M"), x["n"], x["a"], x["b"], round(x["g"], 3), (x["t1"] - x["t0"]) / 3.6e6, round(seen[key(x)], 3), round(x["net"], 3)])
