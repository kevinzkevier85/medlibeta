"""python _test/crop_labels_test.py — the "label may be cut off" warning of auditor/tools/crop_images.py"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditor", "tools"))
import pymupdf
from crop_images import cut_labels

PIC = pymupdf.Rect(100, 200, 300, 350)
CROP = pymupdf.Rect(95, 195, 305, 355)


def page_with(draw):
    page = pymupdf.open().new_page()  # 595 × 842 pt
    page.insert_image(PIC, pixmap=pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 20, 15), False))
    draw(page)
    return page


class CutLabels(unittest.TestCase):
    def warns(self, draw, crop=CROP):
        return cut_labels(page_with(draw), crop)

    def test_label_box_below_picture(self):  # GI 52 station 7
        def draw(p):
            p.draw_rect(pymupdf.Rect(190, 362, 212, 387)); p.insert_text((197, 378), "A")
        self.assertIn("ป้าย A", self.warns(draw))
        self.assertEqual(self.warns(draw, pymupdf.Rect(95, 195, 305, 392)), [])

    def test_arrow_across_the_edge(self):
        self.assertTrue(self.warns(lambda p: p.draw_line((280, 300), (330, 300))))

    def test_straight_arrow_inside(self):
        self.assertEqual(self.warns(lambda p: p.draw_line((150, 300), (250, 300))), [])

    def test_picture_wider_than_crop(self):  # GI 46 station 4
        self.assertTrue(self.warns(lambda p: None, pymupdf.Rect(115, 195, 305, 355)))

    def test_question_text_and_page_number_are_not_labels(self):
        self.assertEqual(self.warns(lambda p: p.insert_text((100, 372), "7.1 Identify organ A")), [])
        top = pymupdf.Rect(95, 40, 305, 355)
        self.assertEqual(self.warns(lambda p: p.insert_text((320, 45), "7"), top), [])


if __name__ == "__main__":
    unittest.main()
