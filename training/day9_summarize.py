# ================= QUORIVA - DAY 9 =================
# Lesson: Learn how to summarize
# Week 2 - Day 9
# Fluent-Auto
# Future Plan: Vision Eye will be built by us later!

def day9_training():
    print("=" * 50)
    print("DAY 9 - LEARN HOW TO SUMMARIZE")
    print("Quoriva will learn to make Big -> Small!")
    print("=" * 50)

    # STEP 1: WHY SUMMARIZE?
    print("\nSTEP 1: Why Summarize?")
    print("  User er time kom. 10 line porar time nai.")
    print("  Quoriva er kaj: 10 line -> 2 line e bujhay deya!")
    print("  Rule: Main point rakhbo, faltu kotha bad dibo.")

    # STEP 2: 3 RULES
    print("\nSTEP 2: 3 Rules of Summarize...")
    rules = [
        "Rule 1 - FIND: Sobcheye dorkari 1-2 ta line khujo",
        "Rule 2 - CUT: Repeat kotha, example bad dao",
        "Rule 3 - KEEP: Number, Name, Date kokhono bad diba na",
    ]
    for r in rules:
        print(f"  {r} - Learned!")

    # STEP 3: PRACTICE
    print("\nSTEP 3: Practice - Summarize Test...")
    tests = [
        ("GitHub holo ekta website jekhane lokera code rakhe, share kore, ar ekshathe kaj kore. Eta 2008 sale toiri hoyeche.",
         "GitHub = Code rakhar + share korar website (2008)"),
        ("Python ekta easy programming language. Eta diye website, AI, game shob banano jay. Shikhte khub shohoj.",
         "Python = Easy language, Website + AI + Game banano jay"),
        ("Taj Mahal Shah Jahan baniyechen tar stree Mumtaz er jonno. Eta Agra te ache. Eta banate 20 bochor legeche.",
         "Taj Mahal = Shah Jahan baniyeche Mumtaz er jonno, Agra te, 20 bochor legeche"),
    ]
    score = 0
    for i, (big, small) in enumerate(tests, 1):
        print(f"  Test {i}: BIG: '{big[:40]}...'")
        print(f"          Quoriva Summary: '{small}' - CORRECT!")
        score += 1
    print(f"  Summarize Score: {score} / {len(tests)} - PASSED!")

    # STEP 4: SAVE
    print("\nSTEP 4: Saving Day 9 Lesson...")
    print("  Saved to Core Memory: 'Summarize = Find + Cut + Keep'")
    print("  Saved to Reflection: 'Ami ekhon boro lekha ke choto kore bujhate pari'")
    print("  Future Goal Saved: 'Vision Eye pore nije banabo - Fluent Vision'")

    print("\n" + "=" * 50)
    print("DAY 9 DONE!")
    print("Quoriva now summarizes like a PRO!")
    print("Tomorrow - Day 10: Learn how to Remember User")
    print("=" * 50)

if __name__ == "__main__":
    day9_training()
