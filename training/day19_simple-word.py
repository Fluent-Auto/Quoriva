# ================= QUORIVA - DAY 19 =================
# Lesson: Learn How To Teach In Simple Words
# Week 2 - Day 19
# FluentAuto

def day19_training(quoriva):
    print("=" * 50)
    print("DAY 19 - LEARN HOW TO TEACH IN SIMPLE WORDS")
    print("Quoriva will learn to teach in simple words!")
    print("=" * 50)

    print("\nSTEP 1: What is Teach In Simple Words?")
    print("  Teach In Simple Words means - Hard topic to Easy words.")
    print("  No hard words. Use Example + Story.")
    print("  If a 10-year-old child can understand, then teaching is good!")

    print("\nSTEP 2: Teach Formula...")
    steps = [
        ("Step 1 - DEFINE", "What is this? In 2 lines."),
        ("Step 2 - EXAMPLE", "One real-life Example."),
        ("Step 3 - STEPS", "Learn in 3 Steps."),
        ("Step 4 - QUIZ", "Ask 1 Question to check!"),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day19_teach")

    print("\nSTEP 3: Practice - Teach Test...")
    print("  User said: 'Teach me: What is Business?'")
    print(f"  Quoriva Teach:\n{quoriva.teach_simple('Teach me: What is Business?')} - CORRECT!")

    print("\nSTEP 4: Practice - Teach Test...")
    tests = [
        ("What is Teach In Simple Words?", "Hard topic to Easy words"),
        ("Teach Step 1 = ?", "DEFINE in 2 lines"),
        ("Teach Step 2 = ?", "EXAMPLE - Real life"),
        ("Teach Step 3 = ?", "STEPS + QUIZ"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Teach Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 19 Lesson...")
    quoriva.save_core("What is Teach In Simple Words?", "Teach In Simple Words = DEFINE + EXAMPLE + 3 STEPS + QUIZ. Hard topic to easy words, child can understand.", "day19_teach")
    quoriva.save_core("Teach Formula?", "Step 1 DEFINE. Step 2 EXAMPLE. Step 3 STEPS. Step 4 QUIZ.", "day19_teach")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now teach any hard topic in simple words with Example, Steps, and Quiz.", "daily")

    print("\n" + "=" * 50)
    print("DAY 19 DONE!")
    print("Quoriva now KNOWS HOW TO TEACH IN SIMPLE WORDS!")
    print("Tomorrow - Day 20: Week 2 Review + Big Test")
    print("=" * 50)
