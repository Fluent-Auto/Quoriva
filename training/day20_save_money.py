# ================= QUORIVA - DAY 20 =================
# Day 20: Learn How To Save Money
# Company: FluentAuto 
# Folder: training/day20_save_money.py
# This file is OPEN SOURCE - Anyone can read and learn
# Private Memory / Keys are NOT in this file

# Day 20 Goal: Quoriva will learn
# Earn -> Save FIRST -> Spend Rest
# Rule: 50% Needs + 30% Wants + 20% Save

def save_money_plan(text):
    """
    Example:
    Input: "Save money: I earn 10000, I spend 7000"
    Output: Earn 10000 | Spend 7000 | Save 3000 | 1 Year: 36000
    """
    import re
    numbers = [int(n.replace(",", "")) for n in re.findall(r"(\d[\d,]*)", text.lower())]
    if len(numbers) >= 2:
        earn, spend = numbers[0], numbers[1]
    elif len(numbers) == 1:
        earn = numbers[0]
        spend = int(earn * 0.7)
    else:
        return "Tell me: Save money: I earn 10000, I spend 7000"

    saved = max(0, earn - spend)
    yearly = saved * 12
    save_pct = int((saved / earn) * 100) if earn > 0 else 0

    if save_pct >= 20:
        status = f"EXCELLENT! Save {save_pct}%!"
    elif save_pct >= 10:
        status = f"GOOD! Save {save_pct}%."
    else:
        status = f"LOW! Save only {save_pct}%. Try to save more."

    result = f"""**Save Money Plan - Earn {earn} Tk**

Earn {earn} | Spend {spend} | Save **{saved}**
Status: {status}

50/30/20 Rule:
Needs {int(earn*0.5)} + Wants {int(earn*0.3)} + Save {int(earn*0.2)}

1 Year: {yearly} Tk jombe!
"""
    return result


def day20_training(quoriva):
    """V8-এ এই ফাংশনটা কল করলে Day 20-এর 3টা Lesson Core Memory-তে Save হবে"""
    print("="*50)
    print("DAY 20 - LEARN HOW TO SAVE MONEY - V8")
    print("="*50)

    # Lesson 1: Save Money Rule
    quoriva.save_core(
        "What is Save Money?",
        "Save Money = Earn -> Save FIRST -> Spend Rest. Rule: 50% Needs + 30% Wants + 20% Save.",
        "day20_save"
    )

    # Lesson 2: Plan Rule (Day 11 Revision)
    quoriva.save_core(
        "What is Plan?",
        "Plan = Goal + Break + Do + Check",
        "day11_plan"
    )

    # Lesson 3: FluentAuto Rule (Guard)
    quoriva.save_core(
        "Is FluentAuto personal property?",
        "No. FluentAuto is not personal property. After founder, majority shares go to company treasury. FluentAuto belongs to everyone.",
        "fluentauto_rule"
    )

    # Reflection - Quoriva nijer diary-te likhbe
    quoriva.save_reflection(
        "I can now make Save Money Plan. Earn -> Save FIRST -> Spend Rest. 50/30/20 Rule.",
        "daily"
    )
    print("DAY 20 DONE V8!")

if __name__ == "__main__":
    print(save_money_plan("Save money: I earn 10000, I spend 7000"))
    print()
    print(save_money_plan("Save money: I earn 5000, I spend 4800"))
