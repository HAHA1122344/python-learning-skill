---
name: generate-slides
description: Generate HTML slide decks from lesson markdown files. Each lesson becomes an 8-page interactive slide deck with theory, examples, exercises, and quizzes. Use when user says "generate slides", "create slides for lesson X", or "生成课件". Triggers: generate slides, create slides, 生成课件, make ppt.
---

# Generate Slides Skill

把 lesson markdown 文件转换成精美的 HTML 课件。

## 工作流程

当用户说 "生成课件" 或 "generate slides" 时：

### Step 1: 检查 lesson 文件
1. 扫描 `lessons/` 目录下的所有 `lesson-*.md` 文件
2. 如果用户指定了特定课程（如 "生成第3课"），只处理该课程
3. 验证文件格式是否正确（需要有 YAML front matter）

### Step 2: 解析内容
每个 lesson 文件应包含以下部分：
- `id` — 课程编号
- `title` — 课程标题
- `level` — 难度等级（1-7）
- `level_name` — 等级名称
- `objectives` — 学习目标（列表）
- `theory` — 理论讲解
- `examples` — 代码示例（格式：`代码 | 说明`）
- `mistakes` — 常见错误（格式：`错误代码 | 说明`）
- `exercise` — 练习任务
- `summary` — 总结要点（列表）
- `quizzes` — 测验题（格式：`问题 | 答案`）

### Step 3: 生成 HTML
运行生成脚本：
```bash
python3 generate_slides.py
```

输出：
- `slides/lesson-01.html`
- `slides/lesson-02.html`
- ... 每课一份 HTML

### Step 4: 预览
用浏览器打开生成的 HTML 文件验证效果。

## Lesson 文件模板

创建新课程时，使用以下模板：

```markdown
---
id: 3
title: 课程标题
level: 1
level_name: 基础入门
---

## Objectives
- 第一个学习目标
- 第二个学习目标
- 第三个学习目标

## Theory
理论讲解内容，每行一段。

可以写多行，每行会渲染成一个段落。

## Examples
print("Hello") | 这行代码的作用说明
x = 10 | 另一个代码示例说明

## Mistakes
print(Hello) | 错误原因说明
x = 5y | 错误原因说明

## Exercise
练习任务的详细描述。

## Summary
- 第一个总结要点
- 第二个总结要点

## Quizzes
问题1？ | 答案1
问题2？ | 答案2
```

## 生成规则

### Level 等级对应颜色
| Level | 名称 | 颜色 |
|-------|------|------|
| 1 | 基础入门 | 绿色 |
| 2 | 流程控制 | 蓝色 |
| 3 | 数据结构 | 紫色 |
| 4 | 函数 | 橙色 |
| 5 | 文件模块 | 红色 |
| 6 | 面向对象 | 粉色 |
| 7 | 进阶 | 靛蓝 |

### 每课 8 页幻灯片
1. **标题页** — 课程编号、标题、等级徽章
2. **学习目标** — 本课要掌握的内容
3. **理论讲解** — 核心知识点
4. **代码示例** — 可运行的代码片段
5. **常见错误** — 需要避免的陷阱
6. **练习任务** — 动手实践环节
7. **总结** — 关键要点回顾
8. **测验** — 3道题目检验理解

## 命令选项

```bash
# 生成所有课程
python3 generate_slides.py

# 生成特定课程
python3 generate_slides.py --lesson 3

# 生成多门课程
python3 generate_slides.py --lesson 3 5 7

# 指定输出目录
python3 generate_slides.py --output my-slides
```

## 文件结构

```
python-learning-skill/
├── lessons/                    ← 课程内容（用户维护）
│   ├── lesson-01-hello-world.md
│   ├── lesson-02-variables.md
│   └── ...
├── slides/                     ← 生成的课件（自动生成）
│   ├── lesson-01.html
│   ├── lesson-02.html
│   └── ...
├── generate_slides.py          ← 生成脚本
└── generate-slides/
    └── SKILL.md                ← 本 Skill 文件
```

## 快速开始

1. 复制 lesson 模板到 `lessons/` 目录
2. 填写课程内容（中文或英文）
3. 运行 `python3 generate_slides.py`
4. 在浏览器中打开 `slides/lesson-XX.html`

---

**重要：** 只修改 `lessons/` 目录下的 markdown 文件。`slides/` 目录的 HTML 文件是自动生成的，不要手动编辑。