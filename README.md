# hello-github

一个用于练习 Git、GitHub 和 Python 基础的入门仓库。

## 第一次 Python 练习

本项目面向 Python 初学者，先使用 Python 自带的标准库，不需要安装第三方包。

### 环境检查（Windows PowerShell）

```powershell
py --version
```

### 运行示例程序

```powershell
py src/main.py
```

### 运行练习测试

```powershell
py -m unittest discover -s tests -v
```

如果测试显示 `OK`，说明当前基础练习通过。

## 目录结构

```text
.
├── hello.py
├── src/
│   └── main.py
├── exercises/
│   └── week01/
│       ├── README.md
│       └── exercise.py
├── tests/
│   └── test_exercise.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 学习建议

1. 先运行程序，不急着修改代码。
2. 阅读每个函数，理解输入、处理和返回值。
3. 按照 `exercises/week01/README.md` 完成挑战。
4. 每完成一项就运行测试，观察结果。

## 原有 GitHub 流程练习

仓库根目录的 `hello.py` 保留为最初的 GitHub 示例程序。
