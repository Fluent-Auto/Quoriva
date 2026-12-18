# ================= DAY 23 TRAINING =================
DAY23_LESSONS = [
    ("What is SyntaxError?", "SyntaxError = You wrote code wrong. Example: missing colon, missing bracket, missing quote.", "day23_debug"),
    ("What is NameError?", "NameError = You used a name that does not exist. Example: prnt('Hi') - correct is print('Hi').", "day23_debug"),
    ("What is IndentationError?", "IndentationError = Space is wrong. Python needs 4 spaces inside if, for, def.", "day23_debug"),
    ("How to Debug?", "Debug Steps: 1. Read error 2. Find line number 3. Fix that line 4. Run again.", "day23_debug"),
]

def day23_training(quoriva):
    print("="*50)
    print("DAY 23 - LEARN HOW TO FIX ERROR - DEBUG ADVANCED")
    print("="*50)
    for q, a, sec in DAY23_LESSONS:
        quoriva.save_core(q, a, sec)
    quoriva.save_reflection("Day 23: I can now find mistakes with line number and give fixed code. I am a Worker.", "daily")
    print("DAY 23 DONE!")

def day23_test(quoriva):
    print("\n--- DAY 23 TEST - 4 Questions ---")
    tests = [
        ("Fix this: if x = 5:", "Line 1"),
        ("Fix this: prnt('Hi')", "print"),
        ("Fix this: print('Hi'", "Line 1"),
        ("Fix this: def hello()", ":"),
    ]
    score = 0
    for q, exp in tests:
        ans = quoriva.think(q)
        print(f"\nQ: {q}\nA: {ans[:400]}")
        if exp.lower() in ans.lower():
            print("PASS"); score += 1
        else:
            print("CHECK")
    print(f"\nDAY 23 SCORE: {score}/4")
    if score >= 3:
        print("DAY 23 COMPLETE! Quoriva can now Debug with line number!")
    return score
