import json
import os
import ollama
from agent.sender_rules import check_sender

KATEGORIEN = ["Wichtig", "Todo", "Bewerbungen", "Newsletter", "Shopping", "Info", "Spam"]

SYSTEM_PROMPT = (
    "Du bist ein E-Mail-Assistent. Ordne die E-Mail in genau eine dieser Kategorien ein:\n"
    "- Wichtig     : dringlich, direkte Anfrage, Entscheidung nötig\n"
    "- Todo        : Aufgabe, Termin, Nachverfolgung nötig\n"
    "- Bewerbungen : Jobangebote, Bewerbungsstatus, Recruiting\n"
    "- Newsletter  : Marketing, Updates, Abonnements\n"
    "- Shopping    : Bestellbestätigungen, Versand, Pakete\n"
    "- Info        : Informationen ohne Handlungsbedarf\n"
    "- Spam        : Werbung, verdächtig, unerwünscht\n\n"
    'Antworte NUR als JSON: {"kategorie": "...", "begruendung": "Ein Satz."}'
)

class EmailClassifier:
    def __init__(self):
        self.model = os.getenv("OLLAMA_MODEL", "llama3.2")
        self.host  = os.getenv("OLLAMA_HOST", "http://localhost:11434")

    def classify(self, sender: str, subject: str, body: str) -> dict:
        known = check_sender(sender)
        if known:
            return {"kategorie": known, "begruendung": f"Absender-Regel: {sender}"}
        prompt = f"Absender: {sender}\nBetreff: {subject}\nInhalt: {body[:500]}"
        try:
            client = ollama.Client(host=self.host)
            response = client.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user",   "content": prompt},
                ],
            )
            text = response["message"]["content"]
            data = json.loads(text[text.find("{"):text.rfind("}")+1])
            if data.get("kategorie") not in KATEGORIEN:
                data["kategorie"] = "Info"
            return data
        except Exception as e:
            return {"kategorie": "Info", "begruendung": f"Fehler: {e}"}
