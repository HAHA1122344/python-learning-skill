---
id: 2
title: 变量与数据类型
level: 1
level_name: 基础入门
---

## Objectives
- 学会创建变量来存储数据
- 认识四种基本数据类型：int、float、str、bool
- 掌握类型之间的转换方法

## Theory
变量就像贴了标签的盒子——你把数据放进去，给盒子起个名字，以后通过名字就能拿到数据。

Python 有四种基本数据类型：
1. int（整数）—— 没有小数点的数字，如 25、-3、0
2. float（浮点数）—— 有小数点的数字，如 1.68、3.14
3. str（字符串）—— 用引号包裹的文字，如 "Alice"
4. bool（布尔值）—— 只有 True 或 False 两个值

Python 会自动判断类型，你不需要手动声明。
用 type() 函数可以查看任何变量的类型。

类型转换函数：
- int() 把其他类型转成整数
- float() 把其他类型转成浮点数
- str() 把其他类型转成字符串

## Examples
name = "小明" | 创建字符串变量，值为"小明"
age = 25 | 创建整数变量，值为25
height = 1.68 | 创建浮点数变量，值为1.68
is_student = True | 创建布尔变量，值为True
print(type(age)) | 显示 <class 'int'>
int("42") | 把字符串"42"转成整数42
str(42) | 把整数42转成字符串"42"

## Mistakes
x = 5y | ❌ 变量名不能以数字开头
int("abc") | ❌ 不能把非数字字符串转成整数
name = Alice | ❌ Alice没加引号，Python会以为它是变量名

## Exercise
写一个程序：
1. 创建四个变量分别存储：姓名（字符串）、年龄（整数）、身高（浮点数）、是否学生（布尔值）
2. 用 print() 打印每个变量的值
3. 用 type() 打印每个变量的类型

## Summary
- 变量用 = 赋值，名字在左边，值在右边
- int = 整数，float = 小数，str = 文字，bool = True/False
- type() 查看类型，int()/float()/str() 转换类型
- Python 自动推断类型，不需要手动声明

## Quizzes
score = 95.5 是什么类型？ | float（浮点数，因为有小数点）
x = "10"; y = 5; print(x + str(y)) 输出什么？ | 105（字符串"10"拼接字符串"5"）
如何把字符串"3.14"转成整数3？ | int(float("3.14"))（先转float再转int）