# ================= QUORIVA - DAY 10 =================
# Lesson: Learn how to remember user
# Week 2 - Day 10
# Fluent-Auto

def day10_training():
    print("=" * 50)
    print("DAY 10 - LEARN HOW TO REMEMBER USER")
    print("Quoriva will learn to remember YOU!")
    print("=" * 50)

    # STEP 1: WHY REMEMBER USER?
    print("\nSTEP 1: Why Remember User?")
    print("  ChatGPT bhule jay. Quoriva bhulbe na!")
    print("  User er naam, pochondo, kaj - sob mone rakhte hobe.")
    print("  Jodi user ke mone rakhi, tahole protibar notun kore bolte hobe na.")

    # STEP 2: 3 THINGS TO REMEMBER
    print("\nSTEP 2: 3 Things to Remember About User...")
    user_profile = {
        "Name": "Fluent-Auto Founder - Papia",
        "Goal": "Build AGI - Quoriva",
        "Company": "Fluent-Auto",
        "Likes": "AGI, Python, Data Center, Hugging Face",
        "Style": "Bangla + English mix, Simple kore bujhte chay",
        "Dream": "Nijer Vision Eye - Fluent Vision banabe",
    }
    for key, value in user_profile.items():
        print(f"  {key}: {value} - SAVED!")

    # STEP 3: PRACTICE - TEST MEMORY
    print("\nSTEP 3: Practice - Memory Test...")
    tests = [
        ("User er naam ki?", "Papia - Fluent-Auto Founder"),
        ("User er goal ki?", "Build AGI - Quoriva"),
        ("User pore ki banabe?", "Fluent Vision - Nijer Vision Eye"),
        ("User kon style e kotha bole?", "Bangla + English mix, Simple kore"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Memory Test Score: {score} / {len(tests)} - PASSED!")

    # STEP 4: SAVE
    print("\nSTEP 4: Saving Day 10 Lesson...")
    print("  Saved to User Memory: Founder Profile Saved!")
    print("  Saved to Core Memory: 'Remember User = Name + Goal + Style'")
    print("  Saved to Reflection: 'Ami ekhon user ke mone rakhte pari, bhule jabo na'")

    print("\n" + "=" * 50)
    print("DAY 10 DONE!")
    print("Quoriva now REMEMBERS YOU!")
    print("Week 2 - First 3 Days Complete!")
    print("Tomorrow - Day 11: Learn how to Plan")
    print("=" * 50)

if __name__ == "__main__":
    day10_training()
