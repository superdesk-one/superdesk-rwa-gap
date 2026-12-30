"""What does the gap cost while you hold? Funding of each perp over the window, and own the share + short the perp.
Usage: python3 funding.py data"""
import statistics as st, sys
from pairs import FUND, NAMES, SLIP, fee

for v in ("xyz", "binance"):
    paid, net = {}, {}
    for n in NAMES:
        if n == "GOLD": continue
        f = FUND[n][v]; days = (f[-1][0] - f[0][0]) / 86_400_000
        paid[n] = 100 * sum(r for _, r in f)
        net[n] = (paid[n] - 2 * (fee(v, n) + SLIP) - 2 * SLIP) / 2 / days * 365  # both legs fully paid
    print(f"{v}: {days:.0f} days, a long paid (median) {st.median(paid.values()):+.2f}%; share + short perp: {st.median(net.values()):+.1f}% a year (median), {sum(x > 0 for x in net.values())} of {len(net)} above zero")
    print("   ", ", ".join(f"{n} {paid[n]:+.2f}% / {net[n]:+.1f}%" for n in sorted(paid, key=lambda n: -paid[n])))
