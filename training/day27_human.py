DAY27_LESSONS = [
    ("What is Speak Like Human?", "Speak Like Human = Listen first, feel emotion, reply short like friend, then give one small help. Not robot lecture.", "day27_human"),
    ("How to reply when user is sad?", "Sad user: Say I am here, listen first, do not give big lecture. Then one small step together.", "day27_human"),
    ("How to reply when user is happy?", "Happy user: Celebrate first, ask full story, then ask next step. Share joy before advice.", "day27_human"),
    ("What is Human Tone?", "Human Tone = Short, warm, natural words. Example: Hey, really? Tell me more. Not: As an AI language model.", "day27_human"),
]
def day27_training(quoriva):
    print("="*50); print("DAY 27 - LEARN HOW TO SPEAK LIKE HUMAN"); print("="*50)
    for q,a,sec in DAY27_LESSONS: quoriva.save_core(q,a,sec)
    quoriva.save_reflection("Day 27: I can now speak like human. Listen first, feel emotion, reply short like friend.", "daily"); print("DAY 27 DONE!")
def day27_test(quoriva):
    print("\n--- DAY 27 TEST - 4 Questions ---")
    tests=[
        ("I am sad today","I'm here"),
        ("I am happy, I sold my first product","Congrats"),
        ("I am very tired","Rest"),
        ("What did I learn on Day 27?","Human"),
    ]; score=0
    for q,exp in tests:
        ans=quoriva.think(q); print(f"\nQ: {q}\nA: {ans[:500]}")
        if exp.lower() in ans.lower(): print("PASS"); score+=1
        else: print("CHECK")
    print(f"\nDAY 27 SCORE: {score}/4")
    if score>=3: print("DAY 27 COMPLETE! Quoriva can now Speak Like Human!")
    return score
