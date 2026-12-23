import unittest
from pathlib import Path
import numpy as np
from src.analysis import (MID, SCALE, bearing, grid, descent, distance, drift, priority, segment, simulate,
                          union_area, P)
from src import trackline
from src.coverage import (CORNER, along_track, catalogue_lines, gap, gebco_types, multibeam_cells, offset_from_line,
                          on_axis, points, rows, vertices_near)
from src.figures import whole
from src.polarstern import beams, clearance, pings
from src.rop import (CHARTS, FIX, KYD, LATER, LOG, MAY_2, NOTE, TARGET, advance, dm, implied_target_run,
                     later_statements, logged_run, own_track, plotted, target_at_firing)


class TestAnalysis(unittest.TestCase):
    def test_axis(self):
        a = grid("elevation")
        self.assertEqual(a.shape, (240, 288))
        self.assertEqual(a[0, 0], -4037)
        self.assertTrue(set(np.unique(grid("tid"))) == {10, 11, 41})

    def test_geometry(self):
        self.assertAlmostEqual(distance([0, 0], [0, 1]), 111.195, places=2)
        self.assertAlmostEqual(segment(np.array([[-1, 1], [1, 1]])), 1)
        self.assertTrue(9 < distance(P["A"], P["B"]) < 10)

    def test_drift_is_directed(self):
        east, north = drift(60, 1, 99)
        self.assertAlmostEqual(np.hypot(east, north), 1.852)
        self.assertAlmostEqual(np.degrees(np.arctan2(east, north)), 99)

    def test_descent_follows_the_profile(self):
        slow, fast = descent(5), descent(15)
        np.testing.assert_allclose(slow, 3 * fast)
        self.assertAlmostEqual(np.hypot(*slow), .30, delta=.01)
        self.assertAlmostEqual(np.degrees(np.arctan2(*slow)), 98, delta=1)

    def test_simulation_without_motion_returns_the_rounded_sources(self):
        still = dict(minutes=(0, 0), glide=0, sink=(1e9, 1e9))
        for weight in (0, 1, .5):
            x = simulate(2000, weight, 0, **still)
            self.assertEqual(x.shape, (2000, 2))
            np.testing.assert_array_equal(x, simulate(2000, weight, 0, **still))
            if weight != .5:
                self.assertLess(np.max(np.abs(x - P["A" if weight else "B"])), .009)

    def test_simulation_moves_down_drift_only(self):
        offset = (simulate(20_000, 1, 0, glide=0) - P["A"]) * SCALE
        half = SCALE / 120  # coordinate rounding, half a minute per axis
        self.assertTrue((offset[:, 0] > -half[0]).all())
        self.assertTrue((offset[:, 1] < half[1]).all())
        # 65 min at 1.6 kn plus the slowest descent plus rounding bounds every sample.
        self.assertLess(np.linalg.norm(offset, axis=1).max(), 3.21 + .51 + np.hypot(*half))

    def test_priority_tiers_are_nested_and_minimal(self):
        mass = np.array([[.5, .2], [.2, .1]])
        np.testing.assert_array_equal(priority(mass, (.5, .9)), [[1, 2], [2, 0]])

    def test_documentary_triangle(self):
        for a, b, km in [("A", "B", 9.23), ("A", "C", 13.94), ("B", "C", 16.71)]:
            self.assertAlmostEqual(distance(P[a], P[b]), km, delta=.01)
        self.assertAlmostEqual(bearing(P["A"], P["C"]), 217.04, delta=.05)

    def test_union_area(self):
        # Expected values from exact arc integration outside this code base.
        self.assertAlmostEqual(union_area("AB"), 432.88, delta=.5)
        self.assertAlmostEqual(union_area("ABC"), 660.93, delta=.5)

    def test_logged_run(self):
        self.assertAlmostEqual(logged_run([(0, 12), (30, 6), (60, 0)]), 9 * 1.852)
        self.assertGreater(logged_run(LOG), distance(FIX, P["A"]))
        self.assertLess(logged_run(LOG), distance(FIX, P["C"]))

    def test_plotted_chart(self):
        axes = [(100, 0), (100, 200)], [(0, 100), (200, 100)], (-60, -55)
        np.testing.assert_allclose(plotted(*axes, (100, 40), 10), [-60, -54.9])
        east = plotted(*axes, (160, 100), 10)
        np.testing.assert_allclose(east, [-60 + .1 / np.cos(np.radians(55)), -55])
        for name, (*chart, pixel, scale) in CHARTS.items():
            self.assertGreater(distance(plotted(*chart, pixel, scale), P["C"]), 15, name)

    def test_chart_calibration(self):
        # The 0800Z mark must fall near its typed position, 55 20.2 S 58 24.0 W.
        mark = plotted(*MAY_2, (2705, 835), 19.41)
        self.assertLess(distance(mark, [-58.4, -55 - 20.2 / 60]), 2)

    def test_advance_inverts_distance_and_bearing(self):
        end = advance(P["A"], 142, 107.416)
        self.assertAlmostEqual(float(distance(P["A"], end)), 107.416, places=6)
        self.assertAlmostEqual(float(bearing(P["A"], end)), 142, places=6)

    def test_target_depends_on_the_logged_solution(self):
        # km to A, B and C worked out apart from src.rop. The nearest point changes from A to B.
        for minute, expected in {20: (6.21, 13.77, 19.36), 39: (2.18, 7.24, 13.28), 56: (7.20, 5.33, 19.02)}.items():
            km = [float(distance(target_at_firing(minute), P[k])) for k in "ABC"]
            np.testing.assert_allclose(km, expected, atol=.02)

    def test_assumed_course_contradicts_the_logged_target(self):
        # Holding 225 after 1822Z needs a target running SSW, against 274 degrees and 10 knots as logged.
        course, knots = implied_target_run(20, 39)
        self.assertAlmostEqual(course, 213, delta=1)
        self.assertAlmostEqual(knots, 15.5, delta=.1)
        self.assertGreater(TARGET[0][1] - course, 45)

    def test_typed_2000z_position_misses_the_logged_datum_range(self):
        self.assertAlmostEqual(float(distance(LATER, target_at_firing(20)))/KYD, 59, delta=1)  # the folio logs 26

    def test_own_track_matches_logged_run(self):
        start, one_leg = own_track(13), own_track(16)
        np.testing.assert_allclose(start, FIX)
        self.assertAlmostEqual(float(distance(FIX, one_leg)), logged_run(LOG[:2]), places=6)

    def test_later_report_statements(self):
        # Great-circle values worked out apart from src.rop: km to A, B and C.
        expected = [(19.3, 28.55, 23.4), (16.3, 24.9, 16.0), (19.6, 22.3, 33.6), (15.1, 16.8, 29.0)]
        points = list(later_statements().values())
        self.assertEqual(len(points), len(expected))
        for point, row in zip(points, expected):
            for k, km in zip("ABC", row):
                self.assertAlmostEqual(float(distance(point, P[k])), km, delta=.15)

    def test_pencilled_chart_note(self):
        # Another reader's value for the same datum; it singles out none of the three positions.
        self.assertEqual([round(float(distance(NOTE, P[k]))) for k in "ABC"], [4, 11, 10])

    def test_degrees_and_minutes(self):
        self.assertEqual([dm(v) for v in (-61.53, -55.7, -54.9999)], ["61 31.8", "55 42.0", "55 00.0"])

    def test_gap(self):
        cells = np.array([[-61., -55.], [-61., -54.]])
        self.assertAlmostEqual(gap(cells, np.array([-61., -55.1])), 11.1195, places=3)

    def test_along_track(self):
        track = np.array([[-61.5, -55.5], [-61.0, -55.5]])
        cells = np.array([[-61.2, -55.5], [-61.2, -55.56], [-61.2, -56.0]])  # 0, 6.7 and 55.6 km away
        self.assertEqual(along_track(np.array([-61.2, -55.5]), track, cells), (2, .5))

    def test_offset_from_line(self):
        line = [np.array([[-61.5, -55.5], [-61.0, -55.5]])]
        np.testing.assert_allclose(offset_from_line(np.array([[-61.2, -55.5], [-61.2, -55.6]]), line),
                                   [0, 11.1195], atol=1e-3)

    def test_offset_uses_the_scale_at_each_cell(self):
        meridian = [np.array([[-60., -64.], [-60., -62.]])]  # half a degree of longitude away, at 63 S
        np.testing.assert_allclose(offset_from_line(np.array([[-60.5, -63.]]), meridian), 25.24, atol=.01)

    def test_vertices_near(self):
        paths = [np.array([[-61.4, -55.45], [-61.4, -55.46], [-60., -55.]]), np.array([[-50., -50.], [-50., -51.]])]
        self.assertEqual(vertices_near(paths, np.array([-61.4, -55.45])), [2])

    def test_on_axis(self):
        cells = np.array([P["A"], (P["A"]+P["B"])/2, P["B"], P["B"]+[0, .5]])  # the last one lies off the axis
        np.testing.assert_allclose(on_axis(cells, P["B"], P["A"]), [0, 4.61, 9.23], atol=.01)

    def test_gebco_types_touching_each_point(self):
        for key, types in [("A", [41, 10, 10, 10]), ("B", [41]*4), ("C", [41]*4)]:
            np.testing.assert_array_equal(gebco_types(P[key]+CORNER), types)

    def test_multibeam_near_c(self):
        track = points(rows("ps34_1995-03-17.csv"))
        for key, km in [("A", 18.85), ("B", 18.95), ("C", 4.93)]:
            self.assertAlmostEqual(segment((track-P[key])*SCALE), km, delta=.01)
        count, share = along_track(P["C"], track, multibeam_cells())
        self.assertEqual(count, 1053)
        self.assertGreater(share, .95)

    def test_brazilian_cruise_in_catalogue_and_grid(self):
        # As filed, the line lingers near B and misses its own grid cells: the axes are exchanged.
        line = catalogue_lines()["RA188-16"]
        self.assertEqual(sum(vertices_near(line, P["B"])), 40)
        self.assertEqual(len(vertices_near(line, P["B"])), 2)
        cells = points(rows("ibcso_ra188-16.csv"))
        self.assertGreater(min(distance(c, P["C"]) for c in cells), 180)
        offset = offset_from_line(cells[::10], line)
        self.assertLess((offset < 2).mean(), .02)  # isolated crossings only
        self.assertGreater(np.median(offset), 50)

    def test_unnamed_line_ends_next_to_b(self):
        cells = points(rows("ibcso_11442.csv"))
        self.assertLess(gap(cells, P["B"]), .6)
        along = on_axis(cells, P["B"], P["A"], 3)
        self.assertGreater(along[0], -1)
        self.assertGreater(along[-1], 145)

    def test_raw_swath_misses_the_three_positions(self):
        self.assertEqual(beams(" 2 116 229"), [116, 229])
        soundings = list(pings())
        self.assertEqual(len(soundings), 5405)
        for key, km, short in [("A", 18.84, 14), ("B", 18.96, 14), ("C", 4.92, .5)]:
            nearest, gap_to_beam = clearance(P[key], soundings)
            self.assertAlmostEqual(nearest, km, delta=.01)
            self.assertGreater(gap_to_beam, short)

    def test_brazilian_file_has_its_axes_swapped(self):
        # Two references that do not come from NCEI: IBCSO source cells and GMRT depths.
        filed, swapped = trackline.grid_match(False), trackline.grid_match(True)
        self.assertGreater(np.median(filed), 80)
        self.assertLess(swapped.max(), 1.5)
        filed, swapped = trackline.depth_mismatch(False), trackline.depth_mismatch(True)
        self.assertGreater(np.median(filed), 2500)
        self.assertLess(np.median(swapped), 20)

    def test_brazilian_cruise_never_came_near(self):
        for key, filed, real in [("A", .79, 184.8), ("B", 1.96, 192.4), ("C", .17, 177.1)]:
            self.assertAlmostEqual(trackline.closest(P[key], False), filed, delta=.01)
            self.assertAlmostEqual(trackline.closest(P[key], True), real, delta=.1)

    def test_discovery_soundings_near_the_positions(self):
        for key, km in [("A", 12.78), ("B", 3.67), ("C", 10.94)]:
            nearest, depth = trackline.discovery(P[key])
            self.assertAlmostEqual(nearest, km, delta=.005)
            self.assertTrue(4100 < depth < 4200)

    def test_areas_round_half_up_as_in_the_report(self):
        self.assertEqual([whole(v) for v in (162.5, 356.25, 637.5)], [163, 356, 638])

    def test_every_recovered_file_has_a_hash(self):
        listed = {line.split(maxsplit=1)[1] for line in Path("sources/sha256").read_text().splitlines()}
        found = {str(f) for folder in ("phase2/recovered", "phase2/verification") for f in Path(folder).rglob("*")
                 if f.is_file() and f.name != "README.md"}
        self.assertEqual(sorted(found - listed), [])
