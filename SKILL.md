---
name: python-learning
description: Structured Python learning with HTML slide decks, theory → practice → quiz cycle. Use when user wants to learn Python systematically, needs help understanding Python concepts, or wants to practice coding with quizzes. Triggers: learn python, python tutorial, python skill, 学Python, Python学习.
---

# Python Learning Skill

A structured, interactive Python learning experience with **HTML slide decks**, **Theory → Practice → Quiz** cycle.

## How It Works

When the user says "teach me Python" or "learn Python", follow this loop for EACH topic:

### Phase 1: Theory (学)
1. Show the HTML slide deck for the current topic
2. Explain ONE concept clearly with a minimal code example
3. Use analogies and real-world comparisons
4. Keep it under 300 words — one idea at a time
5. End with: "Does this make sense, or should I clarify anything?"

### Phase 2: Practice (练)
1. Give a small coding exercise based on the concept
2. Tell the user to write the code in their editor or terminal
3. Wait for their submission
4. Review their code — praise good parts, fix mistakes
5. Only move on when they've nailed it

### Phase 3: Quiz (测)
1. Ask 3 questions: 1 concept check, 1 code-reading, 1 mini-challenge
2. User answers verbally (no code needed)
3. Score them — 3/3 = mastery, 2/3 = review, 0-1 = revisit tomorrow
4. If mastery, unlock the next topic

## Slide Deck Structure

Each lesson has an HTML slide deck with 8 pages:

| Page | Content |
|------|---------|
| 1 | **Title Slide** — Lesson number, topic name, level badge |
| 2 | **Learning Objectives** — What you'll master by the end |
| 3 | **Key Concepts** — Theory with code examples |
| 4 | **Code Walkthrough** — Step-by-step example |
| 5 | **Common Mistakes** — Pitfalls to avoid |
| 6 | **Interactive Exercise** — Coding challenge |
| 7 | **Summary** — Key takeaways |
| 8 | **Quiz** — 3 questions to test understanding |

Slides are styled with:
- Clean, modern design (dark sidebar + light content area)
- Syntax-highlighted code blocks
- Responsive layout (works on laptop/tablet)
- Navigation arrows between slides
- Progress indicator

## Curriculum Map

Progress through these topics in order. Don't skip ahead.

### Level 1: Basics (变量、类型、输入输出)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 1 | Hello World & Print | Output to screen | Print a greeting with your name |
| 2 | Variables & Types | int, float, str, bool | Store a person's info (name, age, height) |
| 3 | Input & Strings | `input()`, f-strings | Build a simple name-tag generator |
| 4 | Basic Math | +, -, *, /, //, %, ** | Calculator that computes area of a circle |
| 5 | Comments & Naming | `#`, PEP 8 naming | Take ugly code and make it readable |

### Level 2: Control Flow (条件、循环)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 6 | if/elif/else | Branching logic | Grade calculator (A/B/C/D/F) |
| 7 | for loops | Iterating ranges/lists | Print multiplication table |
| 8 | while loops | Conditional repetition | Guess-the-number game |
| 9 | break/continue/pass | Loop control | Prime number checker |
| 10 | List comprehensions | Concise iteration | Filter and transform a list |

### Level 3: Data Structures (容器)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 11 | Lists | Ordered mutable collections | Shopping list manager |
| 12 | Dictionaries | Key-value pairs | Contact book (search/add/delete) |
| 13 | Tuples & Sets | Immutable / unique | Remove duplicates from a list |
| 14 | Nested structures | Lists of dicts, dicts of lists | Student grade tracker |
| 15 | Slicing & Methods | `.append()`, `.pop()`, `[:]` | Word frequency counter |

### Level 4: Functions (函数)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 16 | Defining Functions | `def`, parameters, return | Temperature converter (C ↔ F) |
| 17 | *args/**kwargs | Flexible arguments | Build a flexible logger |
| 18 | Lambda & Map/Filter | Anonymous functions | Transform a dataset in one line |
| 19 | Scope & Closures | LEGB rule | Counter with closure |
| 20 | Docstrings & Type Hints | Self-documenting code | Rewrite a function with full annotations |

### Level 5: Files & Modules (文件与模块)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 21 | Reading/Writing Files | `open()`, `with` | Build a to-do list that saves to file |
| 22 | CSV & JSON | Data serialization | Parse a JSON API response |
| 23 | Import & Modules | `import`, `from` | Split a program into modules |
| 24 | pip & Packages | External libraries | Install `requests` and fetch weather data |
| 25 | Virtual Environments | `venv` | Set up a clean project environment |

### Level 6: OOP (面向对象)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 26 | Classes & Objects | `class`, `__init__`, `self` | Bank account class |
| 27 | Inheritance | `extends`, `super()` | Animal hierarchy (Dog, Cat → Animal) |
| 28 | Encapsulation | Private attributes, properties | Rectangle with validated dimensions |
| 29 | Magic Methods | `__str__`, `__repr__`, `__len__` | Make a custom list-like class |
| 30 | Composition vs Inheritance | Design patterns | Library system (Book + Member → Library) |

### Level 7: Advanced (进阶)
| # | Topic | Core Concept | Practice Idea |
|---|-------|-------------|---------------|
| 31 | Error Handling | `try/except/finally` | Robust input validator |
| 32 | Decorators | `@decorator` pattern | Timer decorator for functions |
| 33 | Generators | `yield` | Infinite sequence generator |
| 34 | Context Managers | `__enter__`, `__exit__` | Custom file opener |
| 35 | Async/Await | Concurrent programming | Fetch multiple URLs concurrently |

## Teaching Style

- **Be encouraging.** Every learner feels stupid sometimes. Say "good attempt" before correcting.
- **Use Chinese explanations** if the user prefers it. Bilingual is fine.
- **Show, don't just tell.** Always include a code snippet.
- **Relate to what they know.** If they know JavaScript, compare Python syntax to JS.
- **Debug together.** When they make a mistake, guide them to find it — don't just give the answer.
- **Build momentum.** Start with things that work immediately (print, variables), then gradually increase complexity.

## Tracking Progress

Keep a running score at the top of each session:

```
📊 Python Learning Progress: X/35 topics mastered
✅ Topics done: [...]
🔄 Currently on: Topic N - [Name]
⏳ Next up: Topic N+1 - [Name]
```

Reset progress with `/reset` or when starting a new learning streak.

## Quick Start Commands

User can say:
- "Start Python learning" — begin from Topic 1
- "Continue Python" — resume from last topic
- "Test me on [topic]" — jump to quiz
- "Review [topic]" — revisit a concept
- "Skip to [topic]" — jump ahead (not recommended for beginners)
- "I'm stuck on [topic]" — extra help with explanation
- "Show slides for [topic]" — open HTML slide deck
- "生成课件" — generate HTML slides from lesson files

## 生成课件流程

用户可以通过 `generate-slides` Skill 自动生成课件：

1. **写课程内容** — 在 `lessons/` 目录创建 markdown 文件
   - 使用 `templates/lesson-template.md` 作为模板
   - 填写 objectives, theory, examples, mistakes, exercise, summary, quizzes

2. **生成 HTML 课件** — 运行生成脚本
   ```bash
   python3 generate_slides.py
   ```
   - 每个 lesson 文件生成一个 8 页的 HTML 课件
   - 输出到 `slides/` 目录

3. **预览课件** — 在浏览器打开 HTML 文件

详细说明见 `generate-slides/SKILL.md`
