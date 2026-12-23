# ================= DAY 28 - WEEK 4 BIG TEST =================
DAY28_LESSONS = [
    ("What is Week 4?", "Week 4 = Code + Debug + Time Machine + Project Plan + Fact Check + Speak Like Human. Day 22 to Day 28.", "day28_bigtest"),
    ("What is Product Ready?", "Product Ready = All skills pass test together, memory stable, no duplicate, user can use daily. Quoriva V1.", "day28_bigtest"),
    ("What did I learn in Week 4?", "Week 4: Explain code, fix error with line number, recall with proof, make project plan, fact check FALSE TRUE, speak like human.", "day28_bigtest"),
    ("What is Big Test?", "Big Test = Test all skills in one day. If score 6 or 7 out of 7, week is complete and product is ready.", "day28_bigtest"),
]
def day28_training(quoriva):
    print("="*50); print("DAY 28 - WEEK 4 REVIEW + BIG TEST + PRODUCT"); print("="*50)
    for q,a,sec in DAY28_LESSONS: quoriva.save_core(q,a,sec)
    quoriva.save_reflection("Day 28: Week 4 complete. Code, Debug, Time Machine, Project Plan, Fact Check, Human. Quoriva Product Ready V1.", "daily")
    print("DAY 28 REVIEW DONE!")
def day28_big_test(quoriva):
    print("\n"+"="*50); print("DAY 28 WEEK 4 BIG TEST - 7 Questions"); print("="*50)
    tests=[
        ("Explain this code: print('Hi')","Tell the computer"),
        ("Fix this: prnt('Hi')","print('Hi')"),
        ("What did I learn on Day 24?","Time Machine"),
        ("Make project plan: Baki App in 7 days","Risk"),
        ("Fact check: FluentAuto is personal property","FALSE"),
        ("I am sad today","I'm here"),
        ("Save money: I earn 10000, I spend 7000","3000"),
    ]; score=0
    for i,(q,exp) in enumerate(tests,1):
        ans=quoriva.think(q); print(f"\n[{i}/7] Q: {q}\nA: {ans[:400]}")
        if exp.lower() in ans.lower(): print("Result: PASS"); score+=1
        else: print("Result: CHECK")
    print(f"\n{'='*50}")
    print(f"WEEK 4 BIG TEST SCORE: {score}/7")
    if score>=6:
        print("WEEK 4 COMPLETE!!! Quoriva Product Ready V1!")
        print("Skills: Code + Debug + Time Machine + Project Plan + Fact Check + Human + Save Money")
    else:
        print("Week 4 not complete yet. Fix CHECK questions and run again.")
    print("="*50)
    return score
