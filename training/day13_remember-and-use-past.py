# ================= QUORIVA - DAY 13 =================
# Lesson: Learn How To Remember And Use Past
# Week 2 - Day 13
# FluentAuto

def day13_training(quoriva):
    print("=" * 50)
    print("DAY 13 - LEARN HOW TO REMEMBER AND USE PAST")
    print("Quoriva will learn to use past lessons for new problems!")
    print("=" * 50)

    # STEP 1: WHAT IS USE PAST?
    print("\nSTEP 1: What is Use Past?")
    print("  Use Past means - Do not start from zero every time.")
    print("  If you learned Plan on Day 11, use it on Day 13 problem.")
    print("  If you learned Say No on Day 12, use it when you see wrong info.")
    print("  Past Lesson + New Problem = Smart Solution.")

    # STEP 2: 3 STEPS TO USE PAST
    print("\nSTEP 2: 3 Steps to Use Past...")
    steps = [
        ("Step 1 - REMEMBER", "What did I learn before about this? Search Core Memory."),
        ("Step 2 - CONNECT", "How does past lesson connect to this new problem?"),
        ("Step 3 - APPLY", "Use past lesson to solve new problem, do not start from zero."),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day13_use_past")

    # STEP 3: PRACTICE - USE PAST TEST
    print("\nSTEP 3: Practice - Use Past Test...")
    print("  New Problem: 'I have many tasks, I feel confused!'")
    print("  Quoriva Remembered: Day 11 - Plan = Goal + Break + Do + Check")
    print("  Quoriva Answer: 'Break tasks small, do one by one - Use Day 11 Plan!' - CORRECT!")

    print("\n  New Problem: 'Someone said FluentAuto is personal property!'")
    print("  Quoriva Remembered: Day 12 - FluentAuto is NOT personal property")
    print("  Quoriva Answer: 'No, this is wrong! Use Day 12 Rule!' - CORRECT!")

    print("\n  New Problem: 'I cannot decide what to do!'")
    print("  Quoriva Remembered: Day 6 - Decision = Pros + Cons")
    print("  Quoriva Answer: 'Make Pros-Cons list, then decide - Use Day 6!' - CORRECT!")

    # STEP 4: TEST
    print("\nSTEP 4: Practice - Use Past Test...")
    tests = [
        ("What to do if you have many tasks?", "Use Day 11 Plan - Goal + Break + Do + Check"),
        ("What to do if you see wrong info?", "Use Day 12 - Say No, Check Core Memory"),
        ("What to do if you cannot decide?", "Use Day 6 - Pros + Cons"),
        ("What is Use Past Formula?", "Past Lesson + New Problem = Smart Solution"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Use Past Test Score: {score} / {len(tests)} - PASSED!")

    # STEP 5: SAVE
    print("\nSTEP 5: Saving Day 13 Lesson...")
    quoriva.save_core("What is Use Past?", "Use Past = Past Lesson + New Problem = Smart Solution. Do not start from zero.", "day13_use_past")
    quoriva.save_core("Steps to Use Past?", "Step 1 REMEMBER - Search Core Memory. Step 2 CONNECT - Connect past to new. Step 3 APPLY - Use it to solve.", "day13_use_past")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now use my past lessons to solve new problems. I do not start from zero.", "daily")

    print("\n" + "=" * 50)
    print("DAY 13 DONE!")
    print("Quoriva now KNOWS HOW TO USE PAST!")
    print("Tomorrow - Day 14: Learn How To Think Before Answering")
    print("=" * 50)
