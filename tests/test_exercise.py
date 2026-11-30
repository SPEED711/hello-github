"""第 1 周练习的自动化检查。"""

import unittest

from exercises.week01.exercise import add, greet, is_even, multiply


class TestWeek01Exercises(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("小明"), "你好，小明！欢迎开始学习 Python，今天也要加油！")

    def test_add(self):
        self.assertEqual(add(3, 5), 8)

    def test_add_with_negative_number(self):
        self.assertEqual(add(-2, 5), 3)

    def test_is_even(self):
        self.assertTrue(is_even(8))
        self.assertFalse(is_even(7))
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(-4))

    def test_multiply(self):
        self.assertEqual(multiply(3, 5), 15)
        self.assertEqual(multiply(8, 6), 48)

    def test_multiply_with_zero(self):
        self.assertEqual(multiply(10, 0), 0)


if __name__ == "__main__":
    unittest.main()
