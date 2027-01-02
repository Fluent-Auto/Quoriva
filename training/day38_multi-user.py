DAY38_LESSONS = """
What is Multi User? | Multi User = Each person has separate personal memory. Core lessons are shared, personal diary is private per user.
How to switch user? | Write I am Rahim. Quoriva loads only Rahim personal memory, goals, and baki.
Can one user see another user memory? | No. Personal memory is filtered by user id. Same key for two users must not overwrite each other.
"""
DAY38_TESTS = """
What is Multi User? | separate personal memory
What did I learn on Day 38? | Multi User
"""
def day38_multi_test(quoriva):
    print("\n--- DAY 38 MULTI USER TEST ---")
    steps=[("I am test_a","test_a"),("Remember: my test code is AAA-111","AAA-111"),
           ("I am test_b","test_b"),("What is my test code?","NOT SURE"),
           ("Remember: my test code is BBB-222","BBB-222"),("What is my test code?","BBB-222"),
           ("I am test_a","test_a"),("What is my test code?","AAA-111"),
           ("Forget: my test code","Forgotten"),("I am test_b","test_b"),
           ("Forget: my test code","Forgotten"),("I am owner_001","owner_001")]
    score=0
    for q,expected in steps:
        a=ask(quoriva,q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:250]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 38 MULTI SCORE: {score}/{len(steps)}")
    CHAT_HISTORY.clear()
