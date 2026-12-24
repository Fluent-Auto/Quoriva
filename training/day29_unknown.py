# ================= DAY 29 - UNKNOWN QUESTION =================
# Rule: Personal unknown = NOT SURE, never invent. General = Web. Nonsense = NOT SURE.
PERSONAL_WORDS=["my","amar","আমার","ami","আমি"]
PERSONAL_TOPICS=["name","code","secret","password","age","birthday","address","phone","wife","husband","mother","father","school","job","নাম","কোড","বয়স"]
def is_personal_question(text):
    low=text.lower()
    # Only questions, not commands like "my goal is..."
    if not ("?" in low or low.startswith(("what","who","when","where","how")) or "koto" in low or "ki" in low.split()):
        return False
    words=set(re.findall(r"[a-z]+",low))
    has_personal=bool(words & {"my","amar","ami"}) or "আমার" in low or "আমি" in low
    has_topic=any(t in low for t in PERSONAL_TOPICS)
    return has_personal and has_topic
def is_nonsense(text):
    words=re.findall(r"[a-zA-Z]+",text)
    if not words: return False
    # Keyboard smash has almost no vowels: asdfgh = 1/6, xyzqq = 0/5
    return any(len(w)>=5 and sum(1 for c in w.lower() if c in "aeiou")/len(w) < 0.2 for w in words)
def not_sure_reply(text,reason="personal"):
    if reason=="personal":
        return f"**NOT SURE**\n\nI don't have proof for this in my memory: \"{text}\"\nI will not invent your personal information.\n\nWill you teach me? Write like this:\nRemember: my secret code is 1234"
    return f"**NOT SURE**\n\nI don't understand this clearly: \"{text}\"\nI will not guess.\n\nWill you teach me, or write it in simple words?"
def find_personal_proof(quoriva,text):
    # CRITICAL FIX: proof only from personal_exact sector.
    # Lessons about secret code are NOT proof of the user's secret code.
    low=text.lower()
    topics=[t for t in PERSONAL_TOPICS if t in low]
    for item in reversed(quoriva.user_memory):
        if str(item.get("sector",""))!="personal_exact": continue
        hay=(str(item.get("you",""))+" "+str(item.get("quoriva",""))).lower()
        if any(t in hay for t in topics):
            return str(item.get("quoriva",""))
    return None
DAY29_LESSONS=[
 ("What is Unknown Question?","Unknown Question = No proof in memory. Personal unknown: say NOT SURE, never invent, ask will you teach me.","day29_unknown"),
 ("When to say NOT SURE?","Say NOT SURE when personal info has no proof, or question is nonsense, or internet has no clear answer. Never guess.","day29_unknown"),
 ("What is Personal vs General question?","Personal = my name, my code, my baki. Only memory proof. General = what is bitcoin. Internet with proof label is ok.","day29_unknown"),
 ("How to teach Quoriva?","Write Remember with your exact fact. Quoriva saves it in User Memory, sector personal_exact, and answers with proof later.","day29_unknown"),
]
def day29_training(q):
    print("="*50); print("DAY 29 - UNKNOWN QUESTION - WEEK 5"); print("="*50)
    for a,b,c in DAY29_LESSONS: q.save_core(a,b,c)
    q.save_reflection("Day 29: I say NOT SURE for personal unknown. I never invent.","daily"); print("DAY 29 DONE!")
def day29_test(q):
    tests=[("What is my secret code?","NOT SURE"),("What is my wife name?","NOT SURE"),("asdfgh xyzqq","NOT SURE"),("What did I learn on Day 29?","Unknown")]
    return run_tests(q,"DAY 29",tests)
