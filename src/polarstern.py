"""Raw Hydrosweep soundings of RV Polarstern for 17 March 1995 (PANGAEA 763235).

ASCII "raw Hydrosweep DS" records. ERGNMESS holds one ping: a header line, then
cross-track distances and depths for each side, 29 beams per side, metres.
"""
import gzip
from pathlib import Path
from .analysis import P, distance

RAW = Path(__file__).resolve().parents[1] / "phase2/recovered/awi/950317_hsall.dux.gz"


def beams(line):
    count = int(line[:2])
    return [int(line[i:i + 4]) for i in range(2, 2 + 4 * count, 4)]


def pings(path=RAW):
    """Yield (lon, lat, time, half-swaths). A half-swath is the farthest beam with a depth."""
    with gzip.open(path, "rt", encoding="ascii", errors="replace") as source:
        lines = iter(source)
        for line in lines:
            if line.strip() != "ERGNMESS":
                continue
            head, *body = (next(lines).rstrip("\n") for _ in range(5))
            try:
                sides = [beams(x) for x in body]
                place = float(head[:12]), float(head[12:24]), head[24:38]
            except ValueError:
                continue
            reach = tuple(max((x for x, z in zip(sides[i], sides[i + 1]) if x and z), default=0)
                          for i in (0, 2))
            yield (*place, reach)


def clearance(point, soundings):
    """Distance in km to the nearest ping and least gap to any beam, whichever side it looked at.

    A positive gap means that no beam of the day reached the point.
    """
    reach = [(float(distance(point, p[:2])), max(p[3])/1000) for p in soundings]
    return min(d for d, _ in reach), min(d-r for d, r in reach)


def check():
    soundings = list(pings())
    print("Polarstern 1995 raw file: pings, first and last", len(soundings), soundings[0][2], soundings[-1][2])
    for k in "ABC":
        print("Polarstern 1995 raw file", k, "km to nearest ping, least gap to a beam",
              *[round(x, 2) for x in clearance(P[k], soundings)])
