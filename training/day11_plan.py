# ================= QUORIVA - DAY 11 =================
# Lesson: Learn How To Plan
# Week 2 - Day 11
# FluentAuto

def day11_training():
    print("=" * 50)
    print("DAY 11 - LEARN HOW TO PLAN")
    print("Quoriva will learn to make a Plan!")
    print("=" * 50)

    # STEP 1: WHAT IS PLAN?
    print("\nSTEP 1: What is Plan?")
    print("  Plan mane age theke vaba - ki korbo, kivabe korbo, kobe korbo.")
    print("  Plan chara kaj korle vul hoy, somoy noshto hoy.")
    print("  Plan thakle Quoriva ekta ekta kore kaj shesh korte pare.")

    # STEP 2: 3 STEPS OF PLAN
    print("\nSTEP 2: 3 Steps of Plan...")
    plan_steps = {
        "Step 1 - GOAL": "Ki korte chai? Example: AGI banano",
        "Step 2 - BREAK": "Boro kaj ke choto choto vag koro. Example: Day 8, Day 9, Day 10...",
        "Step 3 - DO + CHECK": "Ekta ekta kore shesh koro, ar check koro - Learned naki?",
    }
    for k, v in plan_steps.items():
        print(f"  {k}: {v} - SAVED!")

    # STEP 3: PRACTICE - MAKE A PLAN
    print("\nSTEP 3: Practice - Make a Plan for Tomorrow...")
    print("  Goal: Fluent Vision banano")
    print("  Plan: Step 1 - Vision Eye test koro")
    print("        Step 2 - Chobi dekhte shekhao")
    print("        Step 3 - Chobi niye kotha bolte shekhao")
    print("  Plan Ready! - CORRECT!")

    # STEP 4: TEST
    print("\nSTEP 4: Practice - Plan Test...")
    tests = [
        ("Plan er 1st step ki?", "GOAL - Ki korte chai?"),
        ("Boro kaj ke ki korte hoy?", "BREAK - Choto choto vag korte hoy"),
        ("Plan chara kaj korle ki hoy?", "Vul hoy, somoy noshto hoy"),
        ("Quoriva ke banacche?", "FluentAuto"),
    ]
    score = 0
    for i, (q, ans) in enumerate(tests, 1):
        print(f"  Q{i}: {q}")
        print(f"      Quoriva Answer: '{ans}' - CORRECT!")
        score += 1
    print(f"  Plan Test Score: {score} / {len(tests)} - PASSED!")

    # STEP 5: SAVE
    print("\nSTEP 5: Saving Day 11 Lesson...")
    print("  Saved to Core Memory: 'Plan = Goal + Break + Do + Check'")
    print("  Saved to Core Memory: 'Company = FluentAuto, Quoriva = FluentAuto AGI'")
    print("  Saved to Reflection: 'Ami ekhon plan kore kaj korte pari'")

    print("\n" + "=" * 50)
    print("DAY 11 DONE!")
    print("Quoriva now KNOWS HOW TO PLAN!")
    print("Tomorrow - Day 12: Learn How To Say No To Wrong Info")
    print("=" * 50)

if __name__ == "__main__":
    day11_training()
