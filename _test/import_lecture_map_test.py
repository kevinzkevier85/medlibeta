"""python _test/import_lecture_map_test.py"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditor", "tools"))
from import_lecture_map import build, LECTURES

PAGES = {r[0]: 50 for r in LECTURES["GI"]}


def mp(**qs):
    return {"pages": PAGES, "questions": qs}


class T(unittest.TestCase):
    def test_skip_off_site_and_empty(self):
        m = mp(**{"GI-51-MCQ-075": {"refs": [{"lecture": "L19", "pages": [3]}]},
                  "GI-49-MCQ-042": {"refs": []},
                  "GI-50-MCQ-012": {"refs": [{"lecture": "L6", "pages": [17, 14, 14]}]}})
        lec, out, warn = build("GI", m, {"lectures": []}, {"GI-50-MCQ-012", "GI-49-MCQ-042"}, {})
        self.assertEqual(out, {"GI-50-MCQ-012": [{"lecture": "L6", "pages": [14, 17]}]})
        self.assertEqual(len(warn), 1)
        self.assertIn("GI-51-MCQ-075", warn[0])

    def test_page_past_end_raises(self):
        m = mp(**{"GI-50-MCQ-012": {"refs": [{"lecture": "L6", "pages": [51]}]}})
        with self.assertRaisesRegex(ValueError, "L6"):
            build("GI", m, {"lectures": []}, {"GI-50-MCQ-012"}, {})

    def test_spec_and_keeps_drive_id(self):
        lec, _, _ = build("GI", mp(), {"lectures": [{"id": "L6", "drive_file_id": "abc"}]}, set(), {"L9": "xyz"})
        by = {l["id"]: l for l in lec}
        self.assertEqual(by["L6"]["drive_file_id"], "abc")
        self.assertEqual(by["L9"]["drive_file_id"], "xyz")
        self.assertNotIn("drive_file_id", by["L3"])
        self.assertEqual(by["L4"]["spec"], {"mcq": 18, "kf": 27, "low": 6})
        self.assertEqual(by["L2"]["pages"], 51)

    def test_offsets_shift_pages_and_counts(self):
        # lecture-toc PDFs on Drive have contents pages in front: page 17 of the original is page 18
        m = mp(**{"GI-50-MCQ-012": {"refs": [{"lecture": "L6", "pages": [17, 14]}]},
                  "GI-47-MCQ-001": {"refs": [{"lecture": "L9", "pages": [50]}]}})
        lec, out, _ = build("GI", m, {"lectures": []}, {"GI-50-MCQ-012", "GI-47-MCQ-001"}, {}, {"L6": 1, "L2": 1})
        by = {l["id"]: l for l in lec}
        self.assertEqual(out["GI-50-MCQ-012"], [{"lecture": "L6", "pages": [15, 18]}])
        self.assertEqual(out["GI-47-MCQ-001"], [{"lecture": "L9", "pages": [50]}])
        self.assertEqual(by["L6"]["pages"], 51)
        self.assertEqual(by["L2"]["pages"], 52)
        self.assertEqual(by["L9"]["pages"], 50)

    def test_offsets_check_original_page_range(self):
        # a page past the end of the original stays an error even if the shifted file is longer
        m = mp(**{"GI-50-MCQ-012": {"refs": [{"lecture": "L6", "pages": [51]}]}})
        with self.assertRaisesRegex(ValueError, "L6"):
            build("GI", m, {"lectures": []}, {"GI-50-MCQ-012"}, {}, {"L6": 1})


if __name__ == "__main__":
    unittest.main()
