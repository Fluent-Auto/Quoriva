DAY32_LESSONS = """
What is Conversation Context? | Conversation Context = Remember last question and last topic in this chat, so follow-up words like example, more, why make sense.
What is Follow-up? | Follow-up = Short next question about same topic. Example: Give an example. Explain more. Why?
What if there is no context? | If chat just started and user says continue, say NOT SURE, we have not talked yet. Never invent past chat.
"""
DAY32_TESTS = """
What is Conversation Context? | last topic
What did I learn on Day 32? | Context
"""
def day32_context_test(quoriva):
    print("\n--- DAY 32 CONTEXT TEST ---")
    CHAT_HISTORY.clear()
    steps=[("What is Focus?","Focus"),("Give an example","Focus"),("What did I just ask?","Give an example"),("Explain more","Focus")]
    score=0
    for q,expected in steps:
        a=ask(quoriva,q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:300]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 32 CONTEXT SCORE: {score}/{len(steps)}")
    CHAT_HISTORY.clear()
