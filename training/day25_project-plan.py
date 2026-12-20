# ================= DAY 25 TRAINING =================
DAY25_LESSONS = [
    ("What is Project Plan?", "Project Plan = Goal + Deadline + Steps by day + Risk + First step today. Big work becomes small steps.", "day25_project"),
    ("How to break a project?", "Break project into 5 parts: 1. Understand 2. Make basic 3. Add features 4. Test 5. Launch and improve.", "day25_project"),
    ("What is Risk in project?", "Risk = What can go wrong. Example: No time, bug, no customer. Write backup plan before starting.", "day25_project"),
    ("What is First Step?", "First Step = Smallest work you can do today in 30 minutes. Do not wait for perfect day.", "day25_project"),
]
def day25_training(quoriva):
    print("="*50); print("DAY 25 - LEARN HOW TO MAKE PROJECT PLAN"); print("="*50)
    for q,a,sec in DAY25_LESSONS: quoriva.save_core(q,a,sec)
    quoriva.save_reflection("Day 25: I can now make project plan with goal, deadline, steps by day, risk, and first step today.", "daily"); print("DAY 25 DONE!")
def day25_test(quoriva):
    print("\n--- DAY 25 TEST - 4 Questions ---")
    tests=[("Make project plan: Baki App in 7 days","Baki"),("Project plan: Learn English in 30 days","30"),("Make project plan: My Business in 14 days","Risk"),("What did I learn on Day 25?","Project Plan")]; score=0
    for q,exp in tests:
        ans=quoriva.think(q); print(f"\nQ: {q}\nA: {ans[:500]}")
        if exp.lower() in ans.lower(): print("PASS"); score+=1
        else: print("CHECK")
    print(f"\nDAY 25 SCORE: {score}/4")
    if score>=3: print("DAY 25 COMPLETE! Quoriva can now make Project Plan!")
    return score
