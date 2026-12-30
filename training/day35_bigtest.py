DAY35_LESSONS = """
What is Week 5 Big Test? | Week 5 Big Test = Test unknown, language, exact memory, context, reminder, and mistake learning together.
What is First Real User? | First Real User = A real person other than maker uses Quoriva and gives honest feedback. Feedback is saved and learned from.
"""
DAY35_TESTS = """
What is Week 5 Big Test? | unknown
What did I learn on Day 35? | Big Test
"""
def day35_big_test(quoriva):
    print("\n--- DAY 35 WEEK 5 BIG TEST ---")
    CHAT_HISTORY.clear()
    steps=[("What is my secret code?","NOT SURE"),
           ("asdfgh xyzqq","NOT SURE"),
           ("Remember: my test code is FLUENT-7429","FLUENT-7429"),
           ("What is my test code?","FLUENT-7429"),
           ("Forget: my test code","Forgotten"),
           ("What is Focus?","phone OFF"),
           ("Give an example","Focus"),
           ("Remind me: drink water in 0 minutes","Reminder set"),
           ("Hello","Reminder: drink water"),
           ("Wrong: Focus means phone ON | Correct: Focus means phone OFF, one work at a time.","learned from my mistake"),
           ("Feedback: Quoriva is good but slow","real feedback")]
    score=0
    for q,expected in steps:
        a=ask(quoriva,q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:250]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 35 BIG TEST SCORE: {score}/{len(steps)}")
    if score==len(steps): print("WEEK 5 COMPLETE! Quoriva is now Personal: unknown-safe, all-language, exact memory, context, reminder, mistake learning.")
    CHAT_HISTORY.clear()
