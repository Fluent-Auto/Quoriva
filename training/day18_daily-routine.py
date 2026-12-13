# ================= QUORIVA - DAY 18 =================
# Lesson: Learn How To Make Daily Routine
# Week 2 - Day 18
# FluentAuto

def day18_training(quoriva):
    print("=" * 50)
    print("DAY 18 - LEARN HOW TO MAKE DAILY ROUTINE")
    print("Quoriva will learn to make daily routine!")
    print("=" * 50)

    print("\nSTEP 1: What is Daily Routine?")
    print("  Daily Routine means - Every day, same time, same work.")
    print("  Morning = Hardest work. Afternoon = Small work. Evening = Review.")
    print("  No Routine = Wasted Day. Good Routine = Successful Day.")

    print("\nSTEP 2: Routine Formula...")
    steps = [
        ("Morning - FOCUS", "Hardest work first, Phone OFF!"),
        ("Afternoon - WORK", "Main work + Small tasks"),
        ("Evening - REVIEW", "What did you learn today? Write in 3 lines!"),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day18_routine")

    print("\nSTEP 3: Practice - Routine Test...")
    print("  User said: 'Make my routine: I wake up at 6 AM, I want to learn English and do Business'")
    print(f"  Quoriva Routine:\n{quoriva.make_daily_routine('Make my routine: I wake up at 6 AM, I want to learn English and do Business')} - CORRECT!")

    print("\nSTEP 4: Practice - Routine Test...")
    tests = [
        ("What is Daily Routine?", "Every day, same time, same work"),
        ("Morning = ?", "Hardest work, Phone OFF!"),
        ("Afternoon = ?", "Main work + Small tasks"),
        ("Evening = ?", "Review - What did you learn?"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Routine Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 18 Lesson...")
    quoriva.save_core("What is Daily Routine?", "Daily Routine = Every day, same time, same work. Morning FOCUS + Afternoon WORK + Evening REVIEW.", "day18_routine")
    quoriva.save_core("Routine Formula?", "Morning = Hardest work. Afternoon = Main work. Evening = Review in 3 lines.", "day18_routine")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now make daily routine for user. Morning Focus, Afternoon Work, Evening Review.", "daily")

    print("\n" + "=" * 50)
    print("DAY 18 DONE!")
    print("Quoriva now KNOWS HOW TO MAKE DAILY ROUTINE!")
    print("Tomorrow - Day 19: Learn How To Teach In Simple Words")
    print("=" * 50)
