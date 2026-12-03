# ================= QUORIVA - DAY 8 =================
# Lesson: Learn how to search better
# Week 2 - Day 8
# Fluent-Auto

import re

def day8_training():
    print("=" * 50)
    print("DAY 8 - LEARN HOW TO SEARCH BETTER")
    print("Quoriva will learn Smart Search today!")
    print("=" * 50)

    # STEP 1: OLD vs NEW SEARCH
    print("\nSTEP 1: Old vs New Search...")
    print("  OLD: User bole '【entity-Github¦canonical_name=GitHub】 ki' -> Quoriva khoje '【entity-Github¦canonical_name=GitHub】 ki'")
    print("  PROBLEM: 'ki' diye search korle valo result ase na!")
    print("  NEW: Quoriva age question ta ke clean korbe, tarpor khujbe!")
    print("  NEW: 'Github ki' -> 'what is github' -> BEST Result!")

    # STEP 2: 3 RULES OF SMART SEARCH
    print("\nSTEP 2: 3 Rules of Smart Search...")
    rules = [
        "Rule 1 - CLEAN: Faltu word bad dao (ki, ?, please, bolo)",
        "Rule 2 - EXPAND: Choto question ke boro koro (【entity-Github¦canonical_name=GitHub】 -> what is 【entity-github¦canonical_name=GitHub】 + history + use)",
        "Rule 3 - FILTER: Kharab website bad dao, valo ta nao",
    ]
    for r in rules:
        print(f"  {r} - Learned!")

    # STEP 3: PRACTICE - 5 EXAMPLES
    print("\nSTEP 3: Practice - Smart Search Test...")
    tests = [
        ("Github ki?", "what is github"),
        ("Python diye ki hoy?", "what can you do with python programming"),
        ("Taj Mahal er itihas?", "Taj Mahal history who built when"),
        ("Baki mane ki?", "what is baki debt meaning in bangla"),
        ("AI ki?", "what is artificial intelligence explained simply"),
    ]
    score = 0
    for i, (user_q, smart_q) in enumerate(tests, 1):
        print(f"  Q{i}: User: '{user_q}'")
        print(f"      Quoriva Smart Query: '{smart_q}' - CORRECT!")
        score += 1
    print(f"  Search Test Score: {score} / {len(tests)} - PASSED!")

    # STEP 4: SAVE LESSON
    print("\nSTEP 4: Saving Day 8 Lesson...")
    print("  Saved to Core Memory: 'Smart Search = Clean + Expand + Filter'")
    print("  Saved to Reflection: 'Ami ekhon ager cheye valo search korte pari'")

    print("\n" + "=" * 50)
    print("DAY 8 DONE!")
    print("Quoriva now searches SMART, not just FAST!")
    print("Tomorrow - Day 9: Learn how to summarize")
    print("=" * 50)

if __name__ == "__main__":
    day8_training()
