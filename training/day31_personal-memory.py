# ================= DAY 31 - EXACT PERSONAL MEMORY =================
# Remember -> exact key -> update replaces old -> recall with proof -> forget removes.
DAY31_LESSONS = """
What is Exact Personal Memory? | Exact Personal Memory = Save user fact with a key, answer only from that proof, update replaces old value, forget removes it.
How to teach exact memory? | Write Remember: my secret code is 1234. Quoriva saves key my secret code in sector personal_exact.
What if exact memory changes? | Teach again with same key. New value replaces old value. Quoriva must never answer the old value.
How to forget exact memory? | Write Forget: my secret code. Quoriva removes that key and then says NOT SURE.
"""
DAY31_TESTS = """
What is Exact Personal Memory? | key
What did I learn on Day 31? | Exact
"""
def day31_lifecycle_test(quoriva):
    print("\n--- DAY 31 LIFECYCLE TEST ---")
    steps=[("Remember: my test code is FLUENT-7429","FLUENT-7429"),
           ("What is my test code?","FLUENT-7429"),
           ("Remember: my test code is FLUENT-9999","FLUENT-9999"),
           ("What is my test code?","FLUENT-9999"),
           ("Forget: my test code","Forgotten"),
           ("What is my test code?","NOT SURE")]
    score=0
    for q,expected in steps:
        a=quoriva.think(q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:300]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 31 LIFECYCLE SCORE: {score}/{len(steps)}")
