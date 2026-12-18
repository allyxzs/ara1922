import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from coffee_lab.core import analyze, demo_request
from coffee_lab.grafico import grafico_svg
from coffee_lab.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ['title', 'subtitle', 'hero', 'list', 'ratio', 'extraction', 'strength', 'verdict', 'under', 'ideal', 'over', 'pour', 'bloom', 'adjust', 'try', 'tryhint', 'run', 'ok', 'err', 'limits']


class TestBrew(unittest.TestCase):
    def test_demo_in_window(self):
        res = analyze(demo_request())
        self.assertEqual(res["ratio"], 16.0)
        self.assertEqual(res["verdict"], "ideal")
        self.assertTrue(18 <= res["extraction_pct"] <= 22)
        self.assertTrue(1.15 <= res["tds_pct"] <= 1.45)
        self.assertEqual(res["schedule"][0]["step"], "bloom")
        self.assertEqual(res["schedule"][0]["add_ml"], 50)  # 2.5 x 20 g
        self.assertEqual(res["schedule"][-1]["to_ml"], 320)

    def test_coarse_cold_short_is_under(self):
        req = demo_request()
        req.update(grind="coarse", temp_c=82, time_s=90)
        res = analyze(req)
        self.assertEqual(res["verdict"], "under")
        self.assertTrue(any("finer" in a for a in res["adjustments"]))

    def test_fine_hot_long_is_over(self):
        req = demo_request()
        req.update(grind="fine", temp_c=99, time_s=420)
        self.assertEqual(analyze(req)["verdict"], "over")

    def test_espresso_ratio(self):
        res = analyze({"method": "espresso", "coffee_g": 18, "water_ml": 36,
                       "grind": "fine", "temp_c": 93, "time_s": 28})
        self.assertEqual(res["ratio"], 2.0)
        self.assertGreater(res["tds_pct"], 5)  # espresso is concentrated

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo", "cafe.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["ratio"], 16.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze({"method": "turkish", "coffee_g": 10, "water_ml": 100,
                     "grind": "fine", "temp_c": 95, "time_s": 120})
        req = demo_request(); req["coffee_g"] = 0
        with self.assertRaises(ValueError):
            analyze(req)
        req = demo_request(); req["grind"] = "powder"
        with self.assertRaises(ValueError):
            analyze(req)

    def test_grafico_deterministic(self):
        res = analyze(demo_request())
        self.assertEqual(grafico_svg(res), grafico_svg(res))
        self.assertIn("pour schedule", grafico_svg(res))


class TestTrilingual(unittest.TestCase):
    def test_page_selector_and_keys(self):
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "ara1922-lang", '"en":{', '"pt":{', '"es":{'):
            self.assertIn(frag, PAGE)
        seg = PAGE.split("const I18N=")[1].split(";\nlet lang")[0]
        for key in KEYS:
            self.assertEqual(seg.count('"%s":' % key), 3, key)

    def test_readmes_linked(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, txt, f + " missing " + link)


if __name__ == "__main__":
    unittest.main()
