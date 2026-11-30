"""第 1 周练习的自动化检查。"""

import unittest

from exercises.week01.exercise import add, greet, is_even


class TestWeek01Exercises(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("小明"), "你好，小明！欢迎开始学习 Python。")

    def test_add(self):
        self.assertEqual(add(3, 5), 8)

    def test_add_with_negative_number(self):
        self.assertEqual(add(-2, 5), 3)

    def test_is_even(self):
        self.assertTrue(is_even(8))
        self.assertFalse(is_even(7))
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(-4))


if __name__ == "__main__":
    unittest.main()
