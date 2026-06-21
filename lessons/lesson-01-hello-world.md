# Lesson 1: Hello World & Print

## Theory (理论)

Python 的第一行代码永远是 `print()`。它的作用就是把内容显示在屏幕上。

```python
print("Hello, World!")
print(42)
print("I love", "Python")
```

**类比：** `print()` 就像你对着喇叭喊话——你给它什么，它就显示什么。

**关键点：**
- 字符串用引号包裹：`"..."` 或 `'...'`
- 数字不用引号：`42`（不是 `"42"`）
- 多个参数用逗号分隔，会自动加空格

**常见错误：**
```python
print(Hello)        # ❌ NameError: Hello 没定义
print("Hello)       # ❌ SyntaxError: 引号没闭合
```

## Practice (练习)

在你的编辑器里写一段代码，完成以下任务：
1. 打印一行 `"Hello, my name is [你的名字]"`
2. 打印一行你的年龄
3. 用一行代码同时打印你的名字和年龄（用逗号分隔）

写完把代码发给我，我来帮你 review。

## Quiz (测验)

回答以下问题：

**Q1 (概念):** `print("5" + "3")` 会输出什么？
- A) `8`
- B) `53`
- C) 报错

**Q2 (读代码):** 下面这段代码有几处错误？
```python
print(Hello World!)
print("I'm learning" "Python")
```

**Q3 (挑战):** 如何用一行 `print()` 输出以下内容？
```
***Python***
```
（提示：可以用多次重复的字符串）
