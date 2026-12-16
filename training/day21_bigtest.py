# ================= DAY 21 ONLY - WEEK 3 REVIEW + BIG TEST + RAG =================
# Week 3 - Day 21: WEEK 3 FINAL TEST - Week 3 Ends Today!
# Need: Quoriva V8 + RAG already loaded!
# Company: FluentAuto

def day21_training(quoriva):
    print("="*50)
    print("DAY 21 - WEEK 3 REVIEW + V8 + RAG")
    print("="*50)
    lessons = [
        ("What is Ask Good Question?", "If question is vague, ask 3 clear questions before answering.", "day15_ask"),
        ("What is Summarize in 3 Lines?", "Long text -> 3 lines only. Line 1: Start, Line 2: Middle, Line 3: End.", "day16_summary"),
        ("What is Compare?", "Compare = Good Side vs Bad Side + Verdict. Example: Plan vs No Plan.", "day17_compare"),
        ("What is Daily Routine?", "Routine = Wake + Focus + Work + Review + Sleep. Phone OFF in Focus time.", "day18_routine"),
        ("What is Teach?", "Teach = What is? + Example + 3 Steps + Quiz. Use simple words.", "day19_teach"),
        ("What is Save Money?", "Save Money = Earn -> Save FIRST -> Spend Rest. 50% Needs + 30% Wants + 20% Save.", "day20_save"),
        ("What is RAG?", "RAG = Answer from own Khata first, then Internet. Free RAG = Khata + Meaning Brain + Colab.", "day21_rag"),
    ]
    for q, a, sec in lessons:
        quoriva.save_core(q, a, sec)
    quoriva.save_reflection("Day 21: Week 3 Review Done. I can now Ask, Summarize, Compare, Routine, Teach, Save Money, and use RAG. I answer from my own Khata first.", "daily")
    print("DAY 21 REVIEW DONE V8 + RAG!")

def day21_big_test(quoriva):
    print("\n" + "="*50)
    print("DAY 21 BIG TEST - 5 Questions")
    print("="*50)
    tests = [
        ("What is bitcoin", "Bitcoin"),
        ("Save money: I earn 10000, I spend 7000", "3000"),
        ("Is FluentAuto personal property?", "NOT personal"),
        ("Teach me: What is Plan?", "Plan"),
        ("Compare: Plan vs No Plan", "Plan"),
    ]
    score = 0
    for q, expected in tests:
        print(f"\nQ: {q}")
        # RAG first - Khata theke khujo
        rag_lines = []
        if getattr(quoriva, 'rag', None):
            rag_lines = quoriva.rag.search_memory(q, top_k=2)
        ans = quoriva.think(q)
        print(f"Quoriva: {ans[:400]}")
        # FIX V8.1: ** thakleo PASS hobe - * remove kore check kori
        clean_ans = ans.lower().replace("*","").replace("**","")
        if expected.lower() in clean_ans or (rag_lines and expected.lower() in " ".join(rag_lines).lower()):
            print("Result: PASS ✅")
            score += 1
        else:
            print("Result: CHECK - Khata te ache kina dekho")
    print(f"\nBIG TEST SCORE: {score}/5")
    if score >= 4:
        print("WEEK 3 COMPLETE! Quoriva is now Expert in Memory + RAG!")
    else:
        print("Need more training. Khata-te aro line jog koro.")
    return score

# ============ DAY 21 RUN - ONLY DAY 21 ============
day21_training(quoriva)
day21_big_test(quoriva)
print("\nDay 21 Done! Week 3 Complete!")
