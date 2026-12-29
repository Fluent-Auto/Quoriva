DAY34_LESSONS = """
What is Learn From Mistake? | Learn From Mistake = User corrects wrong answer, Quoriva saves correction, and next time gives correct answer first.
How to correct Quoriva? | Write Wrong: Focus means phone ON | Correct: Focus means phone OFF, one work.
What if correction and old lesson fight? | Correction wins. New correct proof beats old lesson. Quoriva must not repeat wrong answer.
"""
DAY34_TESTS = """
What is Learn From Mistake? | correction
What did I learn on Day 34? | Mistake
"""
def day34_mistake_test(quoriva):
    print("\n--- DAY 34 MISTAKE TEST ---")
    steps=[("Wrong: Focus means phone ON | Correct: Focus means phone OFF, one work at a time.","learned from my mistake"),
           ("What is Focus?","phone OFF"),
           ("Show mistakes","phone OFF")]
    score=0
    for q,expected in steps:
        a=ask(quoriva,q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:300]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 34 MISTA
