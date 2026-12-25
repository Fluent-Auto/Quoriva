# ================= DAY 30 - ALL LANGUAGE VIA TRANSLATOR =================
# User speaks any language -> translate to English -> think -> translate back.
def detect_language(text):
    if re.search(r"[\u0600-\u06FF]", text): return "ar"
    if re.search(r"[\u0980-\u09FF]", text): return "bn"
    if re.search(r"[\u0900-\u097F]", text): return "hi"
    if re.search(r"[\u3040-\u30FF]", text): return "ja"
    if re.search(r"[\uAC00-\uD7AF]", text): return "ko"
    if re.search(r"[\u4E00-\u9FFF]", text): return "zh"
    low = " " + text.lower() + " "
    hints = {"fr": [" je ", " suis ", " merci ", " aujourd", " bonjour "],
             "es": [" yo ", " estoy ", " gracias ", " hola ", " hoy "],
             "de": [" ich ", " bin ", " danke ", " heute ", " und "],
             "pt": [" eu ", " estou ", " obrigado ", " hoje "],
             "it": [" io ", " sono ", " grazie ", " oggi "]}
    for code, words in hints.items():
        if any(w in low for w in words):
            return code
    return "en"

def ask(quoriva, text):
    # Any language in, same language out
    lang = detect_language(text)
    if lang == "en":
        return quoriva.think(text)
    english = translate_text(text, "en", source_lang=lang)
    print(f"[Translator: {lang} -> en] {english}")
    answer = quoriva.think(english)
    return translate_text(answer, lang, source_lang="en")

DAY30_LESSONS = """
What is All Language? | All Language = User speaks any language, Translator turns it to English, Quoriva thinks, Translator turns answer back.
How does Translator work? | Step 1: Detect language. Step 2: Translate to English. Step 3: Think. Step 4: Translate answer back.
What if Translator fails? | If Translator fails, answer in English. Never stop, never guess language.
Which languages can Quoriva speak? | Bangla, Arabic, Hindi, Urdu, Japanese, Korean, French, German, Spanish and many more through Translator.
"""
DAY30_TESTS = """
What is All Language? | Translator
How does Translator work? | Detect
What did I learn on Day 30? | Language
"""
