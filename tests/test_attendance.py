import unittest

from modules.attendance import calculate_attendance_percentage


class AttendancePercentageTests(unittest.TestCase):
    def test_zero_total_returns_zero(self):
        self.assertEqual(calculate_attendance_percentage(0, 0), 0.0)

    def test_percentage_is_rounded_to_two_decimal_places(self):
        self.assertEqual(calculate_attendance_percentage(1, 3), 33.33)


if __name__ == "__main__":
    unittest.main()
