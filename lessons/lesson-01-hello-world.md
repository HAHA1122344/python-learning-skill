---
id: 1
title: Hello World 与 Print 输出
level: 1
level_name: 基础入门
---

## Objectives
- 理解 print() 函数的作用
- 区分字符串和数字的不同写法
- 学会用逗号分隔打印多个值

## Theory
print() 是 Python 最基本的函数，作用是把内容显示在屏幕上。

你可以把它想象成"对电脑喊话"——你给它什么，它就在屏幕上显示什么。

字符串必须用引号包裹，可以用双引号 "..." 或单引号 '...'
数字不需要加引号，直接写就行

三个关键点：
1. print("Hello") → 屏幕显示 Hello
2. print(42) → 屏幕显示 42
3. print("名字:", "小明") → 屏幕显示 名字: 小明

注意：逗号分隔的多个值，打印时会自动加空格。

## Examples
print("Hello, World!") | 在屏幕显示 Hello, World!
print(42) | 在屏幕显示 42
print("I love", "Python") | 在屏幕显示 I love Python
print("2" + "3") | 在屏幕显示 53（这是字符串拼接，不是数学加法）

## Mistakes
print(Hello) | ❌ 错误！Hello 没加引号，Python 会以为它是一个变量名
print("Hello) | ❌ 错误！引号没有闭合，缺少右边的引号
print("I'm learning") | ✅ 正确！单引号在双引号里面不需要转义

## Exercise
请写一段代码完成以下任务：
1. 用 print() 打印你的名字
2. 用 print() 打印你的年龄（数字）
3. 用一行 print() 同时打印名字和年龄

提示：print("名字", 年龄) 可以一行打印两个值

## Summary
- print() 函数在屏幕上显示输出内容
- 字符串必须加引号，数字不用加
- 逗号分隔多个值，打印时自动加空格
- "2" + "3" 是字符串拼接得 53，不是数学加法

## Quizzes
print("5" + "3") 会输出什么？ | 53（字符串拼接，不是数学加法8）
print(Hello World!) 有几处错误？ | 2处错误——Hello没加引号、World不能直接跟在后面
如何用一行代码打印 ***Python***？ | print("***Python***")