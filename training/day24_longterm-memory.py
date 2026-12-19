# ================= DAY 24 TRAINING =================
DAY24_LESSONS = [
    ("What is Time Machine?", "Time Machine = Recall old lesson with day, exact question, exact answer, and sector as proof. Never guess.", "day24_time"),
    ("What did I learn on Day 20?", "Day 20: Save Money = Earn -> Save FIRST -> Spend Rest. Rule: 50% Needs + 30% Wants + 20% Save.", "day24_time"),
    ("What did I learn on Day 22?", "Day 22: Coding = Giving instructions to a computer. Example: print('Hi') means tell the computer to write 'Hi'.", "day24_time"),
    ("What did I learn on Day 23?", "Day 23: Debug with line number. Read error, find line, fix it, run again.", "day24_time"),
]
def day24_training(quoriva):
    print("="*50)
    print("DAY 24 - TIME MACHINE - RECALL WITH PROOF")
    print("="*50)
    for q, a, sec in DAY24_LESSONS:
        quoriva.save_core(q, a, sec)
    quoriva.save_reflection("Day 24: I can now recall old lessons by day with exact question, exact answer, and sector as proof. I never guess.", "daily")
    print("DAY 24 DONE!")
def day24_test(quoriva):
    print("\n--- DAY 24 TEST - 4 Questions ---")
    tests = [("What did I learn on Day 20?", "Save Money"), ("What did I learn on Day 22?", "Coding"), ("Time Machine: Day 23", "Debug"), ("Show my history", "Day 24")]
    score = 0
    for q, exp in tests:
        ans = quoriva.think(q)
        print(f"\nQ: {q}\nA: {ans[:500]}")
        if exp.lower() in ans.lower():
            print("PASS"); score += 1
        else:
            print("CHECK")
    print(f"\nDAY 24 SCORE: {score}/4")
    if score >= 3:
        print("DAY 24 COMPLETE! Quoriva can now recall with proof!")
    return score
