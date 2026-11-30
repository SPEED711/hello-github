"""第 1 周练习：函数、字符串、数字和布尔值。"""


def greet(name: str) -> str:
    """根据姓名返回问候语。"""
    return f"你好，{name}！欢迎开始学习 Python。"


def add(a: int, b: int) -> int:
    """返回两个整数相加的结果。"""
    return a + b


def is_even(number: int) -> bool:
    """判断一个整数是否为偶数。"""
    return number % 2 == 0


if __name__ == "__main__":
    print(greet("Python 初学者"))
    print("3 + 5 =", add(3, 5))
    print("8 是偶数吗？", is_even(8))

    # TODO（挑战）：自己新增 multiply(a, b) 函数，并为它编写测试。
