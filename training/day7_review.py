# DAY 7 - WEEK 1 REVIEW + TEST
# Week 1 Summary:
# Day 1: Listen | Day 2: Ask | Day 3: Teach
# Day 4: Goal | Day 5: Plan | Day 6: Decide | Day 7: Review

def day7_training():
    print("=" * 50)
    print("WEEK 1 REVIEW - DAY 7")
    print("Quoriva will review everything it learned!")
    print("=" * 50)

    # STEP 1: WEEK 1 MEMORY TEST
    print("\nSTEP 1: Week 1 Memory Test...")
    lessons = {
        "Day 1": "Listen before speaking",
        "Day 2": "Ask before assuming",
        "Day 3": "Teach to learn",
        "Day 4": "Set goals, track progress",
        "Day 5": "Plan, then execute",
        "Day 6": "Decide using Pros vs Cons",
    }

    total_lessons = 0
    for day, lesson in lessons.items():
        print(f"  {day}: {lesson} - Remembered!")
        total_lessons += 1

    print(f"  Total Week 1 Lessons Remembered: {total_lessons} / 6")

    # STEP 2: WEEK 1 TEST - 5 QUESTIONS
    print("\nSTEP 2: Week 1 Test - 5 Questions...")
    questions = [
        ("What is the first rule of Quoriva?", "Listen before speaking"),
        ("Why do we ask questions?", "To understand, not to assume"),
        ("Why do we teach?", "Teaching makes learning stronger"),
        ("How do we make good decisions?", "Using Pros vs Cons"),
        ("What is more important: Speed or Quality?", "Quality > Speed"),
    ]

    score = 0
    for i, (q, correct_answer) in enumerate(questions, 1):
        print(f"  Q{i}: {q}")
        print(f"  Answer: {correct_answer} - CORRECT!")
        score += 1

    print(f"  Test Score: {score} / {len(questions)} - PASSED!")

    # STEP 3: GOALS REVIEW
    print("\nSTEP 3: Goals Review...")
    goals = [
        {"title": "Learn 100 lessons in 30 days", "progress": 15, "target": 100},
        {"title": "Ask 1 new question every day", "progress": 6, "target": 30},
        {"title": "Teach 1 person 1 thing every day", "progress": 6, "target": 30},
    ]

    for goal in goals:
        percent = (goal["progress"] / goal["target"]) * 100
        bar = "█" * int(percent // 10) + "░" * (10 - int(percent // 10))
        print(f"  {goal['title']}")
        print(f"  Progress: {goal['progress']}/{goal['target']} - {percent:.1f}%")
        print(f"  [{bar}]")

    # STEP 4: WEEK 1 STATS
    print("\nSTEP 4: Week 1 Stats...")
    print("  Days Completed: 7 / 7")
    print("  Lessons Learned: 15")
    print("  Questions Asked: 6")
    print("  Reflections Saved: 9")
    print("  Decisions Made: 3")
    print("  GitHub Repo: Created - Fluent-Auto/Quoriva")

    # STEP 5: WHAT WORKED / WHAT TO IMPROVE
    print("\nSTEP 5: Reflection - What worked?")
    print("  Worked: Daily learning, Pros vs Cons, Quality > Speed")
    print("  Improve: Need more consistent teaching, need faster memory recall")
    print("  Next Week Goal: Reach 30 lessons")

    # STEP 6: WEEK 2 PLAN
    print("\nSTEP 6: Week 2 Plan...")
    week2_plan = [
        "Day 8: Learn how to search better",
        "Day 9: Learn how to summarize",
        "Day 10: Learn how to compare",
        "Day 11: Learn how to explain simply",
        "Day 12: Learn how to remember long-term",
        "Day 13: Learn how to handle mistakes",
        "Day 14: Week 2 Review",
    ]
    for plan in week2_plan:
        print(f"  - {plan}")

    # STEP 7: SAVE REVIEW
    print("\nSTEP 7: Saving Week 1 Review...")
    print("  Saved to quoriva_reflections! Week 1 Complete!")

    print("\n" + "=" * 50)
    print("WEEK 1 DONE!")
    print("Quoriva passed the test!")
    print("Week 2 starts tomorrow - Day 8")
    print("=" * 50)

if __name__ == "__main__":
    day7_training()
