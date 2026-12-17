# ================= QUORIVA - DAY 22 =================
# Day 22: Learn How To Code
# Company: FluentAuto | Owner: Azmaeen Mahatab
# Week 4 - WORKER WEEK - Day 22
# Goal: Quoriva will NOT just show code, it will explain code in simple words + fix error

import re

# ---------- DAY 22 LESSONS - RAG NOTEBOOK ----------
DAY22_LESSONS = [
    ("What is Coding?", "Coding = Giving instructions to a computer. Example: print('Hi') means tell the computer to write 'Hi'.", "day22_code"),
    ("What is Python?", "Python = The easiest language. It reads like English. Example: print, if, for.", "day22_code"),
    ("What is = vs == ?", "= means set value. Example: x = 5. == means compare. Example: if x == 5: . If you write = in if, error will come.", "day22_code"),
    ("What is Function?", "Function = Write a task once and use it many times. Example: def hello(): print('Hi'). Then hello() will run it.", "day22_code"),
    ("What is Debug?", "Debug = Find the mistake and fix it. Steps: 1. Read error 2. Find line 3. Fix it 4. Run again.", "day22_code"),
]

def explain_code_simple(code_text):
    """Explain code in simple English."""
    lines = [l.strip() for l in code_text.split("\n") if l.strip()]
    explains = []
    for line in lines[:8]:
        low = line.lower()
        if "print(" in low:
            explains.append(f"`{line}` -> Tell the computer to show this text.")
        elif "def " in low:
            name = line.replace("def ", "").split("(")[0].strip()
            explains.append(f"`{line}` -> This is a Function named `{name}`. You can use it again and again.")
        elif "for " in low:
            explains.append(f"`{line}` -> This is a Loop. It will do the same work again and again.")
        elif "if " in low:
            explains.append(f"`{line}` -> If this condition is true, the code inside will run.")
        elif "=" in line and "==" not in line:
            explains.append(f"`{line}` -> This sets a value.")
        elif "==" in line:
            explains.append(f"`{line}` -> This compares two values. It checks if they are equal.")
        elif "return" in low:
            explains.append(f"`{line}` -> This sends the result back from the function.")
        else:
            explains.append(f"`{line}` -> This line does work.")
    return "\n".join(explains)

def fix_common_error(code_text):
    """Find the most common mistakes."""
    fixes = []
    # 1. Using = inside if
    if re.search(r"if\s+[^=]*[^=!<>]=[^=]", code_text):
        fixes.append("Mistake: You wrote `=` inside `if`. Inside `if` always use `==`. Example: `if x == 5:`")
    # 2. print bracket missing
    if re.search(r"print\s+[^(]", code_text):
        fixes.append("Mistake: Add brackets after `print`. Example: `print('Hi')`")
    # 3. colon missing after def/if/for
    for line in code_text.split("\n"):
        s = line.strip()
        if (s.startswith("def ") or s.startswith("if ") or s.startswith("for ") or s.startswith("while ")) and not s.endswith(":"):
            fixes.append(f"Mistake: `{s}` is missing `:` at the end. You must add `:`")
    # 4. indentation
    if "\t" in code_text and "    " in code_text:
        fixes.append("Tip: Do not mix Tab and Space. Use only 4 spaces.")
    return fixes

def make_calculator_code():
    return """# Calculator App
def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b if b != 0 else "Cannot divide by 0!"

print(calculator(10, 5, "+"))
print(calculator(10, 5, "*"))"""

def make_save_money_code():
    return """# Save Money App
def save_money(earn, spend):
    saved = earn - spend
    print(f"Earn {earn} | Spend {spend} | Save {saved}")
    return saved

print(save_money(10000, 7000))"""

def make_todo_app_code():
    return """# To-Do App - Day 22 Example
tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def show_tasks():
    print("Your Tasks:")
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

add_task("Learn Python")
add_task("Save Money")
show_tasks()
"""

def day22_training(quoriva):
    print("="*50)
    print("DAY 22 - LEARN HOW TO CODE - WEEK 4")
    print("="*50)
    for q, a, sec in DAY22_LESSONS:
        quoriva.save_core(q, a, sec)
    quoriva.save_reflection("Day 22: I can now explain code in simple words and fix common errors. I am becoming a Worker, not just a Student.", "daily")
    print("DAY 22 DONE!")

def day22_test(quoriva):
    print("\n--- DAY 22 TEST ---")
    tests = [
        ("Explain this code: print('Hi')", "Tell the computer"),
        ("Fix this: if x = 5:", "=="),
        ("Make To-Do App", "To-Do"),
    ]
    score = 0
    for q, exp in tests:
        ans = quoriva.think(q)
        print(f"\nQ: {q}\nA: {ans[:400]}")
        if exp.lower() in ans.lower():
            print("PASS"); score+=1
        else:
            print("CHECK")
    print(f"\nDAY 22 SCORE: {score}/3")
    return score
