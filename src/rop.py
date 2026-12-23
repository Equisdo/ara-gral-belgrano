"""Consistency check of the HMS Conqueror report of proceedings, 2 to 4 May 1982.

Every value was read from the scanned folios, not from OCR. Times are Zulu, courses are
degrees true, positions are (longitude, latitude). Folio 146: own position and ordered speeds;
147: firing at 1856 3/4; 149: position at 2000; 152 and 155: track charts (rop.pdf pages 77
and 80, pixels at 300 dpi); 153 to 158: later statements about the cruiser. Ordered speeds are
not a measurement of the target, and the chart positions are a manual digitisation. Nothing
here locates the wreck.
"""
import numpy as np
from .analysis import KM, P, bearing, distance

NM, KYD = 1.852, .9144
FIX = np.array([-61-21/60, -55-23.1/60])           # 1813Z, typed
LATER = np.array([-60-58.3/60, -55-42.6/60])       # 2000Z, typed
LOG = [(13, 21), (16, 6), (22, 21), (36, 8), (43, 18), (50, 6), (56.75, 0)]  # min after 18Z, kn
# Own courses by minute. No course is logged at 1822Z: 225 is assumed to hold until 1836Z.
COURSE = [(13, 225), (36, 40), (50, 0), (52, 10)]
TARGET = [(20, 274, 10), (43, 294, 10), (53, 280, 10.5)]  # minute, course, knots
SOLUTION = {20: (20, 5.2), 39: (45, 4.5), 56: (30, 1.55)}  # minute: bearing, kyd

# Meridian and parallel end points, their degrees, attack datum, pixels per nautical mile.
# The 2 May meridian is labelled 61 W; a handwritten note and the 0800Z position require 60 W.
# At 19.41 px/NM the 0800Z mark, pixel (2705, 835), falls on its typed position, "55 20.2S 58.24W",
# read as 58 24 W.
MAY_2 = ((1669, 420), (1651.5, 1860)), ((830, 1619.5), (2260, 1620.5)), (-60, -56)
MAY_3 = ((1033, 720), (1037.5, 2580)), ((640, 1366), (1980, 1366)), (-62, -55)
CHARTS = {"2 May chart, drawn bar": (*MAY_2, (755, 972), 293/16.8),
          "2 May chart, 0800Z position": (*MAY_2, (755, 972), 19.41),
          "3 May chart, drawn bar": (*MAY_3, (1433, 1886), 318/16.8)}
# Faint note in an unknown hand beside the 2 May datum, probably "55 25.5 S 61 35 W".
NOTE = np.array([-61-35/60, -55-25.5/60])
# Folio 153, signal COR 186: "BELGRANO adrift 55 18S 61 47W at 030500Z", hours after she sank.
ADRIFT = np.array([-61-47/60, -55-18/60])
GAP = np.array([-62-50/60, -54-37/60])  # folio 154, 3 May 2000Z, typed "54 37N 62 50W"
# Folios 156 and 158, 4 May: typed positions at 1113Z and 1351Z.
MAY_4 = np.array([[-60-55/60, -55-52.1/60], [-60-20/60, -55-45.7/60]])


def logged_run(log):
    """Path in km of (minute, knots) entries; each speed holds until the next entry."""
    minute, knots = np.array(log, dtype=float).T
    return (np.diff(minute)*knots[:-1]).sum()/60*NM


def advance(point, course, km):
    """End of a great-circle run, given its initial course."""
    x, y, angle, arc = np.radians([*point, course, km/KM])
    v = np.arcsin(np.sin(y)*np.cos(arc) + np.cos(y)*np.sin(arc)*np.cos(angle))
    u = x + np.arctan2(np.sin(angle)*np.sin(arc)*np.cos(y), np.cos(arc)-np.sin(y)*np.sin(v))
    return np.degrees([u, v])


def own_track(minute):
    """Submarine position by dead reckoning from the 1813Z position, with the logged courses and speeds."""
    point, marks = FIX, sorted({m for m, _ in LOG + COURSE if m < minute} | {minute})
    for start, end in zip(marks, marks[1:]):
        knots, course = ([v for m, v in log if m <= start][-1] for log in (LOG, COURSE))
        point = advance(point, course, knots*(end-start)/60*NM)
    return point


def target_at_firing(minute):
    """Target position at 1856 3/4, carried forward from the fire-control solution of that minute."""
    degrees, kyd = SOLUTION[minute]
    point = advance(own_track(minute), degrees, kyd*KYD)
    ends = [m for m, _, _ in TARGET[1:]] + [LOG[-1][0]]
    for (start, course, knots), end in zip(TARGET, ends):
        point = advance(point, course, knots*max(0, end-max(start, minute))/60*NM)
    return point


def implied_target_run(start, end):
    """Course and knots the target needs between two solutions if the assumed own track were right."""
    first, last = (advance(own_track(m), SOLUTION[m][0], SOLUTION[m][1]*KYD) for m in (start, end))
    return float(bearing(first, last)), float(distance(first, last)/NM/(end-start)*60)


def later_statements():
    """Cruiser positions given or implied on 3 and 4 May, folios 153 to 158."""
    own = MAY_4[0] + (MAY_4[1]-MAY_4[0])*81/158  # 1234Z, between the two typed positions
    return {"signal COR 186, cruiser adrift at 030500Z": ADRIFT,
            "3 May 2000Z, cruiser bears 142, 58 NM from typed position": advance(GAP, 142, 58*NM),
            "4 May 1113Z, typed position about 40 miles SSE of the datum": advance(MAY_4[0], 337.5, 40*NM),
            "4 May 1234Z, own position 40 NM 140 from the attack": advance(own, 320, 40*NM)}


def plotted(meridian, parallel, degrees, pixel, scale):
    """Position of a chart pixel; image rows grow southwards, scale in pixels per nautical mile."""
    top, low, left, right = np.array([*meridian, *parallel], dtype=float)
    origin = top + np.linalg.solve(np.column_stack((low-top, left-right)), left-top)[0]*(low-top)
    axes = np.column_stack([v/np.linalg.norm(v) for v in (right-left, top-low)])
    east, north = np.linalg.solve(axes, pixel-origin)/scale/60
    return np.array([degrees[0] + east/np.cos(np.radians(degrees[1]+north/2)), degrees[1]+north])


def dm(value):
    """Unsigned degrees and decimal minutes, carrying 60.0 into the next degree."""
    degrees, tenths = divmod(round(abs(value)*600), 600)
    return f"{degrees} {tenths/10:04.1f}"


def show(name, point):
    print(f"{name}: {dm(point[1])} S {dm(point[0])} W; km to A, B, C",
          *[round(float(distance(point, P[k])), 1) for k in "ABC"])


def check():
    minutes = LOG[-1][0]-LOG[0][0]
    print("ROP 1813Z position to firing: min, longest run km", minutes, round(logged_run(LOG), 2))
    for k in "ABC":
        km = distance(FIX, P[k])
        print("ROP", k, "km, bearing, mean kn needed; same over 34 min",
              *np.round([km, bearing(FIX, P[k]), *[km/NM*60/m for m in (minutes, 34)]], 1))
    target = target_at_firing(20)
    show("ROP text, target at firing by dead reckoning", target)
    print("ROP target course, knots needed between the 1820Z and 1839Z solutions; logged 274, 10",
          *np.round(implied_target_run(20, 39), 1))
    print("ROP typed 2000Z position to that target at firing, kyd; logged range to the datum 26",
          round(float(distance(LATER, target))/KYD, 1))
    show("ROP text, 2004Z datum 272 deg 26 kyd from typed 2000Z position", advance(LATER, 272, 26*KYD))
    for name, chart in CHARTS.items():
        show(f"ROP {name}, plotted datum", plotted(*chart))
    show("ROP 2 May chart, faint note by an unknown hand, probable reading", NOTE)
    for name, point in later_statements().items():
        show(f"ROP {name}", point)
    for scale in (293/16.8, 19.41):
        point = plotted(*MAY_2, (960, 1069), scale)
        print("ROP 2000Z typed against plotted km", round(scale, 2), distance(LATER, point).round(1))
        show("ROP same 2004Z datum from plotted position", advance(point, 272, 26*KYD))
    print("ROP 1813Z position to that target at firing: km, bearing",
          *np.round([distance(FIX, target), bearing(FIX, target)], 1))
    for minute in (39, 56):
        show(f"ROP text, target at firing from the 18{minute}Z solution", target_at_firing(minute))
    marks = {"1900Z": (609, 942), "2100Z": (709, 805), "midway": (659, 873.5)}
    print("ROP 3 May chart against typed 2000Z position, km",
          *[f"{k} {distance(GAP, plotted(*MAY_3, v, 318/16.8)):.1f}" for k, v in marks.items()])
