import unittest

import cv2
import numpy as np

from Day_4.vision_studio import process_frame


class ProcessFrameTests(unittest.TestCase):
    def test_detects_a_large_moving_region(self):
        baseline = np.zeros((120, 160, 3), dtype=np.uint8)
        _, previous_gray, _ = process_frame(baseline, "Original", None, True)

        moved = baseline.copy()
        cv2.rectangle(moved, (50, 35), (105, 90), (255, 255, 255), -1)
        _, _, motion_detected = process_frame(moved, "Original", previous_gray, True)

        self.assertTrue(motion_detected)

    def test_ignores_a_small_isolated_change(self):
        baseline = np.zeros((120, 160, 3), dtype=np.uint8)
        _, previous_gray, _ = process_frame(baseline, "Original", None, True)

        with_noise = baseline.copy()
        with_noise[60, 80] = (255, 255, 255)
        _, _, motion_detected = process_frame(
            with_noise, "Original", previous_gray, True
        )

        self.assertFalse(motion_detected)


if __name__ == "__main__":
    unittest.main()
