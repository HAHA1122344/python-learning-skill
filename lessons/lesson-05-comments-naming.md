# Lesson 5: Comments & Naming

## Theory (理论)

**注释** 是写给程序员看的，Python 不执行：
```python
# 这是一行注释
x = 10  # 行尾注释
```

**PEP 8 命名规范：**
| 类型 | 命名规则 | 示例 |
|------|---------|------|
| 变量/函数 | snake_case | `user_age`, `calculate_total()` |
| 类名 | PascalCase | `BankAccount`, `UserProfile` |
| 常量 | UPPER_SNAKE | `MAX_RETRIES = 3` |
| 私有属性 | _single_leading | `_internal_value` |

**好名字 vs 坏名字：**
```python
# ❌ 坏
x = 42
y = "Alice"

# ✅ 好
age = 42
name = "Alice"
```

## Practice (练习)

找一个你之前写的代码，做以下改进：
1. 给每个变量加上有意义的注释
2. 把所有变量名改成 snake_case
3. 确保常量全部大写

## Quiz (测验)

**Q1 (概念):** 下面哪个变量名是合法的？
- A) `2nd_place`
- B) `my-var`
- C) `user_name`
- D) `class`

**Q2 (读代码):** 找出下面代码中的命名问题：
```python
MAX_SPEED = 120
userName = "Alice"
x = userName + " drives at " + str(MAX_SPEED) + " km/h"
```

**Q3 (挑战):** 把下面这行代码改写成带注释的多行版本：
```python
result=(price*qty)+(price*qty)*tax_rate
```
