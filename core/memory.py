# Quoriva Core Memory - FluentAuto
# Handles Supabase memory tables

class QuorivaMemory:
    def __init__(self, supabase_client):
        self.db = supabase_client

    def save_core(self, question, answer, sector="general"):
        return self.db.table("quoriva_core_memory").insert({
            "question": question,
            "answer": answer,
            "sector": sector
        }).execute()

    def save_reflection(self, text, reflection_type="daily"):
        return self.db.table("quoriva_reflections").insert({
            "reflection": text,
            "type": reflection_type
        }).execute()

    def get_goals(self):
        return self.db.table("quoriva_goals").select("*").execute()
