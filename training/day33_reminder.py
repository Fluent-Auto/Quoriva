# ================= DAY 33 - PROACTIVE REMINDER =================
import datetime
def parse_reminder(text):
    # Remind me: drink water in 10 minutes / Remind me: call Rahim at 7pm
    body=text.split(":",1)[1].strip() if ":" in text else text
    now=datetime.datetime.now()
    m=re.search(r"(.+?)\s+in\s+(\d+)\s*(minute|minutes|min|hour|hours)\s*$",body,re.I)
    if m:
        mins=int(m.group(2))*(60 if "hour" in m.group(3).lower() else 1)
        return m.group(1).strip(), now+datetime.timedelta(minutes=mins)
    m=re.search(r"(.+?)\s+at\s+(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\s*$",body,re.I)
    if m:
        hour=int(m.group(2)); minute=int(m.group(3) or 0); ap=(m.group(4) or "").lower()
        if ap=="pm" and hour<12: hour+=12
        if ap=="am" and hour==12: hour=0
        when=now.replace(hour=hour,minute=minute,second=0,microsecond=0)
        if when<=now: when+=datetime.timedelta(days=1)
        return m.group(1).strip(), when
    return body, None

def due_reminders(quoriva):
    now=datetime.datetime.now(); due=[]
    for item in list(quoriva.user_memory):
        if str(item.get("sector",""))!="reminder": continue
        try: data=json.loads(item.get("quoriva","{}"))
        except Exception: continue
        try: when=datetime.datetime.fromisoformat(data.get("when",""))
        except Exception: continue
        if when<=now:
            due.append(data.get("task",""))
            key=str(item.get("you","")).lower()
            quoriva.user_memory=[i for i in quoriva.user_memory if str(i.get("you","")).lower()!=key]
            if supabase:
                try: supabase.table("quoriva_user_memory").delete().eq("you_key",key).execute()
                except Exception: pass
    return due

DAY33_LESSONS = """
What is Proactive Reminder? | Proactive Reminder = Quoriva reminds user by itself when time comes, user does not need to ask again.
How to set reminder? | Write Remind me: drink water in 10 minutes. Or Remind me: call Rahim at 7pm.
What if reminder time is not clear? | If time is not clear, ask exact time. Never guess reminder time.
"""
DAY33_TESTS = """
What is Proactive Reminder? | by itself
What did I learn on Day 33? | Reminder
"""
def day33_reminder_test(quoriva):
    print("\n--- DAY 33 REMINDER TEST ---")
    steps=[("Remind me: drink water in 0 minutes","Reminder set"),
           ("Show reminders","drink water"),
           ("Hello","Reminder: drink water")]
    score=0
    for q,expected in steps:
        a=ask(quoriva,q); ok=expected.lower() in a.lower(); score+=ok
        print(f"\nQ: {q}\nA: {a[:300]}\n{'PASS' if ok else 'CHECK'}")
    print(f"\nDAY 33 REMINDER SCORE: {score}/{len(steps)}")
    CHAT_HISTORY.clear()
