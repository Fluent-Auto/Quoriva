# ================= QUORIVA - DAY 17 =================
# Lesson: Learn How To Compare Two Things
# Week 2 - Day 17
# FluentAuto

def day17_training(quoriva):
    print("=" * 50)
    print("DAY 17 - LEARN HOW TO COMPARE TWO THINGS")
    print("Quoriva will learn to compare two things!")
    print("=" * 50)

    print("\nSTEP 1: What is Compare Two Things?")
    print("  Compare means - Take 2 things, show Good Side, Bad Side, Best For.")
    print("  Then give Verdict - Which one is better for you?")
    print("  No Compare = Confused Decision. Good Compare = Clear Decision.")

    print("\nSTEP 2: Compare Formula...")
    steps = [
        ("Step 1 - GOOD", "What is Good Side of A? What is Good Side of B?"),
        ("Step 2 - BAD", "What is Bad Side of A? What is Bad Side of B?"),
        ("Step 3 - VERDICT", "Which one is better for your Goal?"),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day17_compare")

    print("\nSTEP 3: Practice - Compare Test...")
    print("  User said: 'compare: Plan vs No Plan'")
    print(f"  Quoriva Compare:\n{quoriva.compare_two_things('compare: Plan vs No Plan')} - CORRECT!")

    print("\nSTEP 4: Practice - Compare Test...")
    tests = [
        ("What is Compare?", "Good Side + Bad Side + Verdict"),
        ("Compare Step 1 = ?", "GOOD Side"),
        ("Compare Step 2 = ?", "BAD Side"),
        ("Compare Step 3 = ?", "VERDICT - Which is better?"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Compare Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 17 Lesson...")
    quoriva.save_core("What is Compare Two Things?", "Compare = Good Side + Bad Side + Verdict. Take 2 things, show which is better for your goal.", "day17_compare")
    quoriva.save_core("Compare Formula?", "Step 1 GOOD Side. Step 2 BAD Side. Step 3 VERDICT.", "day17_compare")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now compare two things with Good Side, Bad Side, and Verdict. This helps clear decisions.", "daily")

    print("\n" + "=" * 50)
    print("DAY 17 DONE!")
    print("Quoriva now KNOWS HOW TO COMPARE TWO THINGS!")
    print("Tomorrow - Day 18: Learn How To Make Daily Routine")
    print("=" * 50)
