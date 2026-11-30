# 第 1 周：Python 入门

## 本周目标

- 看懂变量、函数、参数和返回值
- 学会使用字符串、整数和布尔值
- 学会运行 Python 文件
- 学会用 `unittest` 检查程序结果

## 开始练习

在仓库根目录打开 PowerShell，运行：

```powershell
py exercises/week01/exercise.py
py -m unittest discover -s tests -v
```

## 练习任务

1. 阅读 `exercise.py`，说出每个函数接收什么参数、返回什么结果。
2. 修改 `greet(name)` 的问候语，保留姓名，并运行测试。
3. 自己新增一个 `multiply(a, b)` 函数，返回两个数字相乘的结果。
4. 在 `tests/test_exercise.py` 中为 `multiply` 增加至少两个测试：一个普通数字用例，一个包含 0 的用例。
5. 尝试给 `is_even(number)` 传入 0、正数和负数，观察结果。

## 验收标准

- [ ] 能独立运行 `src/main.py`
- [ ] 能解释 `greet`、`add`、`is_even` 的作用
- [ ] 原有单元测试全部通过
- [ ] 新增的 `multiply` 测试通过
- [ ] 能说明为什么函数需要使用 `return`

## 遇到问题时

- `py` 无法识别：先检查 Python Launcher 是否安装。
- 找不到文件：确认 PowerShell 当前目录是仓库根目录。
- 测试失败：先看报错中的测试名称和实际结果，再检查函数返回值。

不用一次全部记住。先运行、再阅读、最后修改。
