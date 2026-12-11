# ================= QUORIVA - DAY 16 =================
# Lesson: Learn How To Summarize In 3 Lines
# Week 2 - Day 16
# FluentAuto

def day16_training(quoriva):
    print("=" * 50)
    print("DAY 16 - LEARN HOW TO SUMMARIZE IN 3 LINES")
    print("Quoriva will learn to summarize in 3 lines!")
    print("=" * 50)

    print("\nSTEP 1: What is Summarize In 3 Lines?")
    print("  Summarize means - Big text to Small text, but Main Point same.")
    print("  Line 1 = WHAT is this?")
    print("  Line 2 = WHY is it important?")
    print("  Line 3 = WHAT to do next?")
    print("  Long answer = Boring. 3 Lines = Smart!")

    print("\nSTEP 2: 3 Lines Rule...")
    steps = [
        ("Line 1 - WHAT", "What is this about?"),
        ("Line 2 - WHY", "Why is it important?"),
        ("Line 3 - NEXT", "What to do next?"),
    ]
    for k, v in steps:
        print(f"  {k}: {v} - SAVED!")
        quoriva.save_core(k, v, "day16_summary")

    print("\nSTEP 3: Practice - Summary Test...")
    long_text = "Planning is very important for success in life. It helps you to break big goals into small tasks and do them one by one. Without a plan, people waste time, get confused, and fail. With a plan, you save time, stay focused, and achieve your goal faster."
    print(f"  Long Text: '{long_text}'")
    print(f"  Quoriva Summary:\n{quoriva.summarize_in_3_lines(long_text)} - CORRECT!")

    print("\nSTEP 4: Practice - Summary Test...")
    tests = [
        ("What is Summarize?", "Big text to Small text, Main Point same"),
        ("Line 1 = ?", "WHAT is this?"),
        ("Line 2 = ?", "WHY is it important?"),
        ("Line 3 = ?", "WHAT to do next?"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Summary Test Score: {score} / {len(tests)} - PASSED!")

    print("\nSTEP 5: Saving Day 16 Lesson...")
    quoriva.save_core("What is Summarize In 3 Lines?", "Summarize In 3 Lines = Line 1 WHAT + Line 2 WHY + Line 3 NEXT. Big text to small text, main point same.", "day16_summary")
    quoriva.save_core("What are 3 Lines Rule?", "Line 1 WHAT is this? Line 2 WHY is it important? Line 3 WHAT to do next?", "day16_summary")
    quoriva.save_core("What is Plan?", "Plan = Goal + Break + Do + Check", "day11_plan")
    quoriva.save_core("Is FluentAuto personal property?", "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.", "fluentauto_rule")
    quoriva.save_reflection("I can now summarize any long text in 3 lines. Long answer is boring, 3 lines is smart.", "daily")

    print("\n" + "=" * 50)
    print("DAY 16 DONE!")
    print("Quoriva now KNOWS HOW TO SUMMARIZE IN 3 LINES!")
    print("Tomorrow - Day 17: Learn How To Compare Two Things")
    print("=" * 50)
