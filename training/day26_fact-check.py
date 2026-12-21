# ================= DAY 26 TRAINING =================
DAY26_LESSONS = [
    ("What is Fact Check?", "Fact Check = Claim + Proof + Verdict. TRUE, FALSE, or NOT SURE. Never guess, show proof from memory or internet.", "day26_fact"),
    ("How to fact check?", "Steps: 1. Read claim 2. Check Core Memory 3. Check internet 4. Give verdict with proof.", "day26_fact"),
    ("What is Proof?", "Proof = Exact lesson, sector, or source that shows true or false. Without proof, say NOT SURE.", "day26_fact"),
    ("What is Verdict?", "Verdict = Final decision: TRUE means correct, FALSE means wrong, NOT SURE means do not believe yet.", "day26_fact"),
]
def day26_training(quoriva):
    print("="*50); print("DAY 26 - LEARN HOW TO FACT CHECK"); print("="*50)
    for q,a,sec in DAY26_LESSONS: quoriva.save_core(q,a,sec)
    quoriva.save_reflection("Day 26: I can now fact check with claim, proof, and verdict. I never guess.", "daily"); print("DAY 26 DONE!")
def day26_test(quoriva):
    print("\n--- DAY 26 TEST - 4 Questions ---")
    tests=[
        ("Fact check: FluentAuto is personal property","FALSE"),
        ("Fact check: Plan = Goal + Break + Do + Check","TRUE"),
        ("Fact check: Bitcoin needs bank","FALSE"),
        ("What did I learn on Day 26?","Fact Check"),
    ]; score=0
    for q,exp in tests:
        ans=quoriva.think(q); print(f"\nQ: {q}\nA: {ans[:500]}")
        if exp.lower() in ans.lower(): print("PASS"); score+=1
        else: print("CHECK")
    print(f"\nDAY 26 SCORE: {score}/4")
    if score>=3: print("DAY 26 COMPLETE! Quoriva can now Fact Check with proof!")
    return score
