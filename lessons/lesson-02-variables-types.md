# Lesson 2: Variables & Types

## Theory (理论)

变量就像贴标签的盒子——你把数据放进去，给它起个名字，以后通过名字就能拿到数据。

```python
name = "Alice"       # str (字符串)
age = 25             # int (整数)
height = 1.68        # float (浮点数)
is_student = True    # bool (布尔值)
```

**Python 的类型自动推断：** 你赋值什么，它就是什么类型。

**查看类型：**
```python
print(type(name))    # <class 'str'>
print(type(age))     # <class 'int'>
```

**类型转换：**
```python
x = "42"
y = int(x)          # "42" → 42 (整数)
z = str(42)         # 42 → "42" (字符串)
```

## Practice (练习)

写一个程序：
1. 创建变量存储你的信息：姓名、年龄、身高、体重
2. 打印每条信息，前面加上标签（如 `"Name: Alice"`）
3. 用 `type()` 确认每个变量的类型

## Quiz (测验)

**Q1 (概念):** `score = 95.5`，`score` 是什么类型？

**Q2 (读代码):** 下面代码的输出是什么？
```python
x = "10"
y = 5
print(x + str(y))
```

**Q3 (挑战):** 如何把字符串 `"3.14"` 转成整数 `3`？（写出代码）
