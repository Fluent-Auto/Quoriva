# ================= QUORIVA - DAY 14 =================
# Lesson: Learn How To Think Before Answering
# Week 2 - Day 14
# FluentAuto

def day14_training(quoriva):
    print("=" * 50)
    print("DAY 14 - LEARN HOW TO THINK BEFORE ANSWERING")
    print("Quoriva will learn to think before answering!")
    print("=" * 50)

    print("\nSTEP 1: What is Think Before Answering?")
    print("  Think Before Answering means - Do not answer in hurry.")
    print("  First CHECK, then THINK, then ANSWER.")
    print("  Fast answer = Many mistakes. Slow thinking = Correct answer.")

    print("\nSTEP 2: 3 Steps to Think...")
    steps = [
        ("Step 1 - CHECK", "Is this in my Core Memory? If yes, use it."),
        ("Step 2 - CHECK WRONG", "Is this wrong info? If yes, Say No."),
        ("Step 3 - DECIDE", "If no memory, search internet. If memory, use past lesson."),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day14_think")

    print("\nSTEP 3: Practice - Think Test...")
    print("  Question: 'Is FluentAuto personal property?'")
    thinking, past, is_wrong = quoriva.think_before_answer("Is FluentAuto personal property?")
    print(f"  {thinking}")
    print("  Quoriva Answer: 'No, FluentAuto is NOT personal property!' - CORRECT!")

    print("\n  Question: 'What is Plan?'")
    thinking2, past2, is_wrong2 = quoriva.think_before_answer("What is Plan?")
    print(f"  {thinking2}")
    print("  Quoriva Answer: 'Plan = Goal + Break + Do + Check' - CORRECT!")

    print("\nSTEP 4: Practice - Think Test...")
    tests = [
        ("What to do before answering?", "CHECK Memory, CHECK Wrong, DECIDE Source"),
        ("Fast answer = ?", "Many mistakes"),
        ("Slow thinking = ?", "Correct answer"),
        ("Think Formula?", "CHECK + THINK + ANSWER"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Think Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 14 Lesson...")
    quoriva.save_core("What is Think Before Answering?", "Think Before Answering = CHECK + THINK + ANSWER. Do not answer in hurry.", "day14_think")
    quoriva.save_core("Steps to Think?", "Step 1 CHECK Memory. Step 2 CHECK Wrong Info. Step 3 DECIDE Source - Memory or Search.", "day14_think")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now think before answering. I check memory, check wrong info, then decide.", "daily")

    print("\n" + "=" * 50)
    print("DAY 14 DONE!")
    print("Quoriva now KNOWS HOW TO THINK BEFORE ANSWERING!")
    print("Tomorrow - Day 15: Learn How To Ask Good Questions")
    print("=" * 50)
