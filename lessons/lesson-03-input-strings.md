# Lesson 3: Input & Strings

## Theory (理论)

`input()` 让用户在终端输入内容。注意：**input 永远返回字符串！**

```python
name = input("What's your name? ")
print(f"Hello, {name}!")
```

**f-string (格式化字符串)** — Python 最强大的字符串功能：
```python
age = 25
print(f"I am {age} years old")    # I am 25 years old
print(f"Next year: {age + 1}")    # Next year: 26 (可以直接算！)
```

**字符串方法：**
```python
text = "  Hello World  "
text.strip()        # "Hello World" (去掉首尾空格)
text.upper()        # "  HELLO WORLD  "
text.lower()        # "  hello world  "
text.replace("World", "Python")  # "  Hello Python  "
len(text)           # 14 (字符串长度)
```

## Practice (练习)

做一个简单的自我介绍程序：
1. 用 `input()` 问用户名字、年龄、城市
2. 用 f-string 拼出一段自我介绍
3. 把名字转成大写再显示

示例输出：
```
我叫 ALICE，今年 25 岁，来自北京。
```

## Quiz (测验)

**Q1 (概念):** `input("Enter age: ")` 返回的是什么类型？

**Q2 (读代码):** 下面输出什么？
```python
x = "python"
print(x.capitalize() + "3")
```

**Q3 (挑战):** 用户输入 `"  Hello  "`，如何用一行代码得到 `"hello"`（全小写+去空格）？
