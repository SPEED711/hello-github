"""hello-github 示例脚本。"""


def greet(name: str) -> str:
    """返回一句问候。"""
    return f"Hello, {name}! 这是你的第一次 Git 提交。"


if __name__ == "__main__":
    print(greet("GitHub"))
