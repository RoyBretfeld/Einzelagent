import logging
import os
import time
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

from agent.gmail_client import GmailClient
from agent.classifier import EmailClassifier
from agent.label_config import LABEL_ACTIONS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("email_agent.log", encoding="utf-8"),
    ],
)
log = logging.getLogger("email_agent")

class EmailAgent:
    def __init__(self):
        self.gmail      = GmailClient()
        self.classifier = EmailClassifier()
        self.interval   = int(os.getenv("CHECK_INTERVAL", 900))
        self.processed  = 0
        self.started_at = datetime.now()

    def run_once(self) -> int:
        log.info("── Check gestartet ──────────────────────────")
        mails = self.gmail.fetch_unseen()
        if not mails:
            log.info("Keine neuen Mails.")
            return 0
        log.info(f"{len(mails)} neue Mail(s) gefunden.")
        for mail in mails:
            result      = self.classifier.classify(mail.sender, mail.subject, mail.body)
            kategorie   = result["kategorie"]
            action      = LABEL_ACTIONS.get(kategorie)
            label_info  = f"→ {action.label} {'[archiviert]' if action.archive else '[Posteingang]'}" if action else ""
            log.info(f"[{kategorie:12s}]  Von: {mail.sender[:40]:<40}  Betreff: {mail.subject[:50]}")
            log.info(f"               {label_info}")
            if action:
                try:
                    self.gmail.apply_label(mail.uid, action.label, archive=action.archive)
                except Exception as e:
                    log.error(f"Label fehlgeschlagen: {e}")
            self.gmail.mark_seen(mail.uid)
            self.processed += 1
        log.info(f"── Fertig | Gesamt: {self.processed} ──")
        return len(mails)

    def run(self) -> None:
        log.info(f"Email Agent gestartet — Intervall: {self.interval}s")
        while True:
            try:
                self.run_once()
            except Exception as e:
                log.error(f"Fehler: {e}")
            time.sleep(self.interval)

if __name__ == "__main__":
    EmailAgent().run()
