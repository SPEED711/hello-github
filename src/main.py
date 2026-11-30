"""项目入口：运行后向你打个招呼。"""


def main() -> None:
    """程序从这里开始执行。"""
    name = input("请输入你的名字：").strip()

    if not name:
        name = "Python 初学者"

    print(f"你好，{name}！欢迎来到 hello-github。")
    print("今天的目标：认识 Python 函数，并完成第一周练习。")


if __name__ == "__main__":
    main()
