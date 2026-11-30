"""第 1 周练习：函数、字符串、数字和布尔值。"""


def greet(name: str) -> str:
    """根据姓名返回问候语。"""
    return f"你好，{name}！欢迎开始学习 Python，今天也要加油！"


def add(a: int, b: int) -> int:
    """返回两个整数相加的结果。"""
    return a + b

def multiply(a: int, b: int) -> int:
    """返回两个整数相乘的结果。"""
    return a * b

def is_even(number: int) -> bool:
    """判断一个整数是否为偶数。"""
    return number % 2 == 0


if __name__ == "__main__":
    print(greet("小明"))
    print(greet("小红"))
    print("3 + 5 =", add(3, 5))
    print("8 是偶数吗？", is_even(8))
        # 练习：创建四种不同类型的变量
    name = "小明"
    age = 16
    height = 1.75
    is_student = True

    # 输出变量内容
    print("姓名：", name)
    print("年龄：", age)
    print("身高：", height)
    print("是否是学生：", is_student)

    # 查看变量的数据类型
    print(type(name))
    print(type(age))
    print(type(height))
    print(type(is_student))
        
    # 条件判断练习
    if age >= 18:
        print("判断结果：已经成年")
    else:
        print("判断结果：尚未成年")

    print("3 × 5 =", multiply(3, 5))
    print("8 × 6 =", multiply(8, 6))
    print("10 × 0 =", multiply(10, 0))

    # TODO（挑战）：自己新增 multiply(a, b) 函数，并为它编写测试。
