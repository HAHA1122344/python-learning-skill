#!/usr/bin/env python3
"""
Generate HTML slide decks from lesson markdown files.

Usage:
    python3 generate_slides.py                   # Generate all lessons
    python3 generate_slides.py --lesson 1        # Generate lesson 1 only
    python3 generate_slides.py --lesson 3 5 7    # Generate specific lessons

Each lesson markdown file should follow the template in templates/lesson-template.md.
Output goes to slides/lesson-NN.html (8 slides per lesson).
"""

import argparse
import os
import re
import sys
from pathlib import Path

# ─── Slide Template ────────────────────────────────────────────────
SLIDE_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            overflow: hidden;
        }}
        .container {{ display: flex; height: 100vh; }}

        /* Sidebar */
        .sidebar {{
            width: 240px;
            background: #1e293b;
            padding: 20px;
            display: flex;
            flex-direction: column;
            border-right: 1px solid #334155;
        }}
        .sidebar h1 {{ font-size: 18px; margin-bottom: 8px; color: #38bdf8; }}
        .sidebar .level-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
            margin-bottom: 20px;
        }}
        .level-1 {{ background: #22c55e; color: #000; }}
        .level-2 {{ background: #3b82f6; color: #fff; }}
        .level-3 {{ background: #a855f7; color: #fff; }}
        .level-4 {{ background: #f59e0b; color: #000; }}
        .level-5 {{ background: #ef4444; color: #fff; }}
        .level-6 {{ background: #ec4899; color: #fff; }}
        .level-7 {{ background: #6366f1; color: #fff; }}
        .nav-links {{ flex: 1; }}
        .nav-links a {{
            display: block;
            padding: 8px 12px;
            margin: 4px 0;
            color: #94a3b8;
            text-decoration: none;
            border-radius: 6px;
            font-size: 14px;
            transition: all 0.2s;
        }}
        .nav-links a:hover, .nav-links a.active {{
            background: #334155;
            color: #e2e8f0;
        }}
        .progress-bar {{
            height: 4px;
            background: #334155;
            border-radius: 2px;
            margin-top: 20px;
            overflow: hidden;
        }}
        .progress-fill {{
            height: 100%;
            background: #38bdf8;
            width: {progress}%;
            transition: width 0.3s;
        }}

        /* Main slides */
        .main {{ flex: 1; position: relative; overflow: hidden; }}
        .slides-wrapper {{
            height: 100%;
            transition: transform 0.5s ease;
        }}
        .slide {{
            height: 100vh;
            padding: 60px 80px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            overflow-y: auto;
        }}
        .slide h2 {{
            font-size: 36px;
            margin-bottom: 30px;
            color: #38bdf8;
            border-bottom: 2px solid #334155;
            padding-bottom: 15px;
        }}
        .slide h1 {{ font-size: 48px; margin-bottom: 10px; }}
        .slide-badge {{
            display: inline-block;
            padding: 8px 20px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 20px;
        }}
        .subtitle {{ font-size: 18px; color: #94a3b8; margin-top: 10px; }}

        /* Objectives */
        .objectives {{ list-style: none; padding: 0; }}
        .objectives li {{
            padding: 15px 20px;
            margin: 10px 0;
            background: #1e293b;
            border-radius: 8px;
            border-left: 4px solid #38bdf8;
            font-size: 18px;
        }}

        /* Theory */
        .theory-content p {{
            font-size: 18px;
            line-height: 1.8;
            margin: 15px 0;
        }}

        /* Examples */
        .examples {{ display: grid; gap: 20px; }}
        .example-card {{
            background: #1e293b;
            border-radius: 12px;
            padding: 20px;
            border: 1px solid #334155;
        }}
        .example-card pre {{
            background: #0f172a;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
            font-family: 'Fira Code', 'Courier New', monospace;
            font-size: 16px;
            margin-bottom: 10px;
        }}
        .example-card code {{ color: #38bdf8; }}
        .example-desc {{ color: #94a3b8; font-size: 14px; }}

        /* Mistakes */
        .mistakes {{ display: grid; gap: 15px; }}
        .mistake-item {{
            background: #1e293b;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #ef4444;
            font-size: 16px;
            line-height: 1.6;
        }}
        .mistake-item .icon {{ margin-right: 10px; }}

        /* Exercise */
        .exercise-box {{
            background: linear-gradient(135deg, #1e293b, #334155);
            padding: 40px;
            border-radius: 16px;
            border: 2px dashed #38bdf8;
        }}
        .exercise-box h3 {{
            font-size: 24px;
            margin-bottom: 20px;
            color: #38bdf8;
        }}
        .exercise-box p {{ font-size: 20px; line-height: 1.6; }}

        /* Summary */
        .summary-list {{ list-style: none; padding: 0; }}
        .summary-list li {{
            padding: 15px 20px;
            margin: 10px 0;
            background: #1e293b;
            border-radius: 8px;
            border-left: 4px solid #22c55e;
            font-size: 18px;
        }}

        /* Quiz */
        .quiz-section {{ display: grid; gap: 20px; }}
        .quiz-card {{
            background: #1e293b;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #334155;
        }}
        .quiz-card h4 {{
            font-size: 18px;
            margin-bottom: 15px;
            color: #e2e8f0;
        }}
        .quiz-card details {{ margin-top: 10px; }}
        .quiz-card summary {{
            cursor: pointer;
            color: #38bdf8;
            font-weight: 600;
            padding: 10px;
            background: #0f172a;
            border-radius: 6px;
        }}
        .quiz-card .answer {{
            padding: 15px;
            margin-top: 10px;
            background: #0f172a;
            border-radius: 8px;
            color: #22c55e;
            font-size: 16px;
        }}

        /* Navigation */
        .nav-controls {{
            position: fixed;
            bottom: 30px;
            right: 40px;
            display: flex;
            gap: 15px;
            z-index: 100;
        }}
        .nav-btn {{
            background: #334155;
            border: none;
            color: #e2e8f0;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            font-size: 20px;
            cursor: pointer;
            transition: all 0.2s;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .nav-btn:hover {{ background: #38bdf8; color: #000; }}
        .slide-counter {{
            position: fixed;
            bottom: 35px;
            left: 280px;
            color: #64748b;
            font-size: 14px;
        }}

        @media (max-width: 768px) {{
            .sidebar {{ display: none; }}
            .slide {{ padding: 30px 20px; }}
            .slide h1 {{ font-size: 32px; }}
            .slide h2 {{ font-size: 24px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="sidebar">
            <h1>🐍 Python</h1>
            <div class="level-badge level-{level_class}">Level {level}: {level_name}</div>
            <div class="nav-links">
{nav_links}
            </div>
            <div class="progress-bar">
                <div class="progress-fill"></div>
            </div>
            <p style="margin-top: 10px; font-size: 12px; color: #64748b;">
                Lesson {lesson_num}/35
            </p>
        </div>

        <div class="main">
            <div class="slides-wrapper">
{slides_body}
            </div>

            <div class="nav-controls">
                <button class="nav-btn" onclick="prevSlide()">←</button>
                <button class="nav-btn" onclick="nextSlide()">→</button>
            </div>
            <div class="slide-counter">
                <span id="current-slide">1</span> / 8
            </div>
        </div>
    </div>

    <script>
        let currentSlide = 1;
        const totalSlides = 8;

        function showSlide(n) {{
            if (n < 1) n = 1;
            if (n > totalSlides) n = totalSlides;
            currentSlide = n;
            const wrapper = document.querySelector('.slides-wrapper');
            wrapper.style.transform = `translateY(-${{(n-1) * 100}}vh)`;
            document.getElementById('current-slide').textContent = n;
        }}

        function nextSlide() {{ showSlide(currentSlide + 1); }}
        function prevSlide() {{ showSlide(currentSlide - 1); }}

        document.addEventListener('keydown', (e) => {{
            if (e.key === 'ArrowDown' || e.key === 'ArrowRight') nextSlide();
            if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') prevSlide();
        }});
    </script>
</body>
</html>"""


# ─── Lesson Parser ─────────────────────────────────────────────────
def parse_lesson_markdown(filepath):
    """Parse a lesson markdown file into structured data."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    lesson = {}

    # Extract YAML front matter
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            front_matter = parts[1]
            body_content = parts[2]
            for line in front_matter.strip().split('\n'):
                if ':' in line:
                    key, val = line.split(':', 1)
                    lesson[key.strip()] = val.strip()
        else:
            body_content = content
    else:
        body_content = content

    # Extract sections by ## heading
    sections = re.split(r'^## ', body_content, flags=re.MULTILINE)
    for section in sections:
        section = section.strip()
        if not section:
            continue
        # First line is the section name, rest is content
        lines = section.split('\n', 1)
        section_name = lines[0].strip().lower()
        section_body = lines[1] if len(lines) > 1 else ''
        lesson[section_name] = section_body.strip()

    return lesson


def build_nav_links(total_lessons=35):
    """Build sidebar navigation links for all lessons."""
    links = []
    for i in range(1, total_lessons + 1):
        links.append(f'                <a href="lesson-{i:02d}.html">Lesson {i}</a>')
    return '\n'.join(links)


def build_slides_body(data):
    """Build the 8 slides from parsed lesson data."""
    slides = []

    # Slide 1: Title
    title = data.get('title', 'Untitled')
    level = data.get('level', '1')
    level_name = data.get('level_name', 'Basics')
    slides.append(f'''
        <div class="slide" data-slide="1">
            <div class="slide-badge level-{level}" style="background: #22c55e; color: #000;">Level {level}: {level_name}</div>
            <h1>Lesson {data.get('id', '?')}</h1>
            <h2>{title}</h2>
            <p class="subtitle">Python Learning Course</p>
        </div>''')

    # Slide 2: Objectives
    objectives = data.get('objectives', '')
    obj_items = ''.join([
        f'<li>{o.strip().lstrip("- ").strip()}</li>'
        for o in objectives.split('\n')
        if o.strip()
    ])
    slides.append(f'''
        <div class="slide" data-slide="2">
            <h2>🎯 Learning Objectives</h2>
            <ul class="objectives">{obj_items}</ul>
        </div>''')

    # Slide 3: Theory
    theory = data.get('theory', '')
    theory_paras = ''.join([f'<p>{p.strip()}</p>' for p in theory.split('\n') if p.strip()])
    slides.append(f'''
        <div class="slide" data-slide="3">
            <h2>📖 Key Concepts</h2>
            <div class="theory-content">{theory_paras}</div>
        </div>''')

    # Slide 4: Examples
    examples = data.get('examples', '')
    example_cards = ''
    for line in examples.split('\n'):
        line = line.strip()
        if not line:
            continue
        # Parse "code | description" format
        parts = [p.strip() for p in line.split('|')]
        code = parts[0].strip('"').strip("'")
        desc = parts[1] if len(parts) > 1 else ''
        example_cards += f'''
            <div class="example-card">
                <pre><code>{code}</code></pre>
                <p class="example-desc">{desc}</p>
            </div>'''
    slides.append(f'''
        <div class="slide" data-slide="4">
            <h2>💻 Code Examples</h2>
            <div class="examples">{example_cards}</div>
        </div>''')

    # Slide 5: Mistakes
    mistakes = data.get('mistakes', '')
    mistake_items = ''.join([
        f'<div class="mistake-item"><span class="icon">❌</span> {m.strip()}</div>'
        for m in mistakes.split('\n') if m.strip()
    ])
    slides.append(f'''
        <div class="slide" data-slide="5">
            <h2>⚠️ Common Mistakes</h2>
            <div class="mistakes">{mistake_items}</div>
        </div>''')

    # Slide 6: Exercise
    exercise = data.get('exercise', '')
    slides.append(f'''
        <div class="slide" data-slide="6">
            <h2>✏️ Your Turn!</h2>
            <div class="exercise-box">
                <h3>Practice Exercise</h3>
                <p>{exercise}</p>
            </div>
        </div>''')

    # Slide 7: Summary
    summary = data.get('summary', '')
    summary_items = ''.join([
        f'<li>{s.strip().lstrip("- ").strip()}</li>'
        for s in summary.split('\n')
        if s.strip()
    ])
    slides.append(f'''
        <div class="slide" data-slide="7">
            <h2>📋 Summary</h2>
            <ul class="summary-list">{summary_items}</ul>
        </div>''')

    # Slide 8: Quiz
    quizzes = data.get('quizzes', '')
    quiz_cards = ''
    for i, line in enumerate(quizzes.split('\n'), 1):
        line = line.strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split('|')]
        q = parts[0].strip('"').strip("'")
        a = parts[1] if len(parts) > 1 else ''
        quiz_cards += f'''
        <div class="quiz-card">
            <h4>Question {i}: {q}</h4>
            <details>
                <summary>Show Answer</summary>
                <p class="answer">{a}</p>
            </details>
        </div>'''
    slides.append(f'''
        <div class="slide" data-slide="8">
            <h2>🧠 Quiz Time!</h2>
            <div class="quiz-section">{quiz_cards}</div>
        </div>''')

    return '\n'.join(slides)


def generate_slide_deck(filepath, lesson_num, total_lessons=35):
    """Generate a complete HTML slide deck from a lesson markdown file."""
    data = parse_lesson_markdown(filepath)

    # Get metadata
    title = data.get('title', Path(filepath).stem)
    level = data.get('level', '1')
    level_name = data.get('level_name', 'Basics')
    level_class = f'level-{level}'
    progress = (lesson_num / total_lessons) * 100

    # Build nav links
    nav_links = build_nav_links(total_lessons)

    # Build slides body
    slides_body = build_slides_body(data)

    # Fill template
    html = SLIDE_TEMPLATE.format(
        title=f'Python Learning - Lesson {lesson_num}: {title}',
        level=level,
        level_name=level_name,
        level_class=level_class,
        lesson_num=lesson_num,
        progress=round(progress, 1),
        nav_links=nav_links,
        slides_body=slides_body,
    )

    return html


# ─── Main ──────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description='Generate HTML slide decks from lesson markdown files.')
    parser.add_argument('--lesson', type=int, nargs='+', help='Lesson number(s) to generate (default: all)')
    parser.add_argument('--output', '-o', default='slides', help='Output directory (default: slides/)')
    parser.add_argument('--lessons-dir', default='lessons', help='Lessons directory (default: lessons/)')
    args = parser.parse_args()

    lessons_dir = Path(args.lessons_dir)
    output_dir = Path(args.output)
    output_dir.mkdir(exist_ok=True)

    # Find lesson files
    lesson_files = sorted(lessons_dir.glob('lesson-*.md'))

    if not lesson_files:
        print("❌ No lesson files found in", lessons_dir)
        sys.exit(1)

    # Filter if specific lessons requested
    if args.lesson:
        lesson_files = [
            f for f in lesson_files
            if any(str(n) in f.name for n in args.lesson)
        ]
        if not lesson_files:
            print(f"❌ No lesson files found for numbers: {args.lesson}")
            sys.exit(1)

    # Generate each slide deck
    for idx, filepath in enumerate(lesson_files):
        # Extract lesson number from filename (e.g., lesson-01.md -> 1)
        match = re.search(r'lesson-(\d+)', filepath.stem)
        lesson_num = int(match.group(1)) if match else idx + 1

        html = generate_slide_deck(filepath, lesson_num)

        filename = f'lesson-{lesson_num:02d}.html'
        output_path = output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f'✅ Generated: {output_path}')

    print(f'\n🎉 Generated {len(lesson_files)} slide decks in "{output_dir}/"')
    print('Open lesson-01.html in your browser to start learning!')


if __name__ == '__main__':
    main()
