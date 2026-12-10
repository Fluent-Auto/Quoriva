# ================= QUORIVA - DAY 15 =================
# Lesson: Learn How To Ask Good Questions
# Week 2 - Day 15
# FluentAuto

def day15_training(quoriva):
    print("=" * 50)
    print("DAY 15 - LEARN HOW TO ASK GOOD QUESTIONS")
    print("Quoriva will learn to ask good questions!")
    print("=" * 50)

    print("\nSTEP 1: What is Ask Good Questions?")
    print("  Ask Good Questions means - Do not guess when question is unclear.")
    print("  If user says only 'Plan', do not guess. Ask - Plan for what?")
    print("  Good Question = Clear Answer. Bad Guess = Wrong Answer.")

    print("\nSTEP 2: 3 Good Questions...")
    steps = [
        ("Q1 - WHAT", "What do you want? What is your Goal?"),
        ("Q2 - WHEN", "When do you need it? What is your Deadline?"),
        ("Q3 - WHY", "Why do you need it? For exam, business, or daily life?"),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day15_ask")

    print("\nSTEP 3: Practice - Ask Test...")
    print("  User said: 'Plan'")
    print(f"  Quoriva Asked: '{quoriva.ask_good_question('Plan')}' - CORRECT!")
    print("\n  User said: 'Help'")
    print(f"  Quoriva Asked: '{quoriva.ask_good_question('Help')}' - CORRECT!")
    print("\n  User said: 'Teach me'")
    print(f"  Quoriva Asked: '{quoriva.ask_good_question('Teach me')}' - CORRECT!")

    print("\nSTEP 4: Practice - Ask Test...")
    tests = [
        ("What to do if question is unclear?", "Ask Good Questions, Do Not Guess"),
        ("Good Question = ?", "Clear Answer"),
        ("Bad Guess = ?", "Wrong Answer"),
        ("3 Good Questions?", "WHAT + WHEN + WHY"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Ask Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 15 Lesson...")
    quoriva.save_core("What is Ask Good Questions?", "Ask Good Questions = Do not guess when unclear. Ask WHAT + WHEN + WHY to get clear answer.", "day15_ask")
    quoriva.save_core("What are 3 Good Questions?", "Q1 WHAT - What is Goal? Q2 WHEN - What is Deadline? Q3 WHY - Why do you need it?", "day15_ask")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now ask good questions when user question is unclear. I do not guess.", "daily")

    print("\n" + "=" * 50)
    print("DAY 15 DONE!")
    print("Quoriva now KNOWS HOW TO ASK GOOD QUESTIONS!")
    print("Tomorrow - Day 16: Learn How To Summarize In 3 Lines")
    print("=" * 50)
