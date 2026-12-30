"""15-minute candles and funding of the same asset on five perp venues -> data/<venue>-<name>.json (public endpoints)."""
import json, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

NAMES = "NVDA TSLA AAPL MSFT AMZN META GOOGL AMD MU INTC COIN HOOD MSTR PLTR CRCL ORCL NFLX AVGO TSM GOLD".split()
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
STEP = 900_000
END = int(time.time() * 1000) // STEP * STEP
START = END - 52 * 86_400_000

def cex(n): return "XAU" if n == "GOLD" else n

def get(url, body=None):
    for n in range(5):
        try:
            req = urllib.request.Request(url, data=body and json.dumps(body).encode(),
                                         headers={"content-type": "application/json", "user-agent": "candles/1"})
            return json.load(urllib.request.urlopen(req, timeout=20))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return None
        except Exception:
            pass
        time.sleep(1.5 * (n + 1))
    return None

def xyz(n):
    r = get("https://api.hyperliquid.xyz/info", {"type": "candleSnapshot", "req": {"coin": f"xyz:{n}", "interval": "15m", "startTime": START, "endTime": END}})
    return [[c["t"], float(c["o"]), float(c["c"]), float(c["v"]) * float(c["c"])] for c in r or []]

def binance(n, base="fapi.binance.com/fapi/v1", sym=None):
    sym, out, t = sym or f"{cex(n)}USDT", [], START
    while t < END:
        r = get(f"https://{base}/klines?symbol={sym}&interval=15m&startTime={t}&limit=1000")
        if not r: break
        out += [[c[0], float(c[1]), float(c[4]), float(c[7])] for c in r]; t = r[-1][0] + STEP
    return out

def bybit(n):
    out, e = [], END
    while e > START:
        r = ((get(f"https://api.bybit.com/v5/market/kline?category=linear&symbol={cex(n)}USDT&interval=15&start={START}&end={e}&limit=1000") or {}).get("result") or {}).get("list")
        if not r: break
        out += [[int(c[0]), float(c[1]), float(c[4]), float(c[6])] for c in r]; e = int(r[-1][0]) - 1
    return out

def bitget(n):
    out, e = [], END
    while e > START:
        r = (get(f"https://api.bitget.com/api/v2/mix/market/history-candles?symbol={cex(n)}USDT&productType=usdt-futures&granularity=15m&endTime={e}&limit=200") or {}).get("data")
        if not r: break
        out += [[int(c[0]), float(c[1]), float(c[4]), float(c[6])] for c in r]; e = min(int(c[0]) for c in r)
    return [c for c in out if c[0] >= START]

def gate(n):
    out, t = [], START // 1000
    while t < END // 1000:
        r = get(f"https://api.gateio.ws/api/v4/futures/usdt/candlesticks?contract={cex(n)}_USDT&interval=15m&from={t}&to={min(t + 900 * 1900, END // 1000)}")
        if r is None: break
        out += [[c["t"] * 1000, float(c["o"]), float(c["c"]), float(c["sum"])] for c in r]; t += 900 * 1901
    return out

def fund_xyz(n):
    out, t = [], START
    while True:
        r = get("https://api.hyperliquid.xyz/info", {"type": "fundingHistory", "coin": f"xyz:{n}", "startTime": t})
        if not r: break
        out += [[f["time"], float(f["fundingRate"])] for f in r]; t = r[-1]["time"] + 1
        if len(r) < 500: break
    return out

def fund_binance(n):
    r = get(f"https://fapi.binance.com/fapi/v1/fundingRate?symbol={cex(n)}USDT&startTime={START}&limit=1000")
    return [[f["fundingTime"], float(f["fundingRate"])] for f in r or []]

def job(a):
    f, tag, n = a
    rows = sorted({r[0]: r for r in f(n)}.values())
    (OUT / f"{tag}-{n}.json").write_text(json.dumps(rows))
    return tag, n, len(rows)

if __name__ == "__main__":
    fast = [(f, t, n) for n in NAMES for f, t in ((binance, "binance"), (bybit, "bybit"), (bitget, "bitget"), (gate, "gate"), (fund_binance, "fund_binance"))]
    slow = [(f, t, n) for n in NAMES for f, t in ((xyz, "xyz"), (fund_xyz, "fund_xyz"))]
    with ThreadPoolExecutor(10) as a, ThreadPoolExecutor(3) as b:
        x, y = a.map(job, fast), b.map(job, slow)
        res = list(x) + list(y)
    fx = binance("", "api.binance.com/api/v3", "USDCUSDT"); (OUT / "usdcusdt.json").write_text(json.dumps(fx))
    print("window", START, END, "usdc", len(fx))
    for n in NAMES: print(n, *[f"{t}={c}" for t, m, c in res if m == n])
