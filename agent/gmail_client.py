"""
Gmail IMAP Client
Liest ungelesene Mails aus dem Posteingang und setzt Labels.
"""
import os
from dataclasses import dataclass
from imap_tools import MailBox, AND


@dataclass
class EmailMessage:
    uid: str
    sender: str
    subject: str
    body: str
    date: str


class GmailClient:
    def __init__(self):
        self.address  = os.environ["GMAIL_ADDRESS"]
        self.password = os.environ["GMAIL_APP_PASSWORD"]
        self.host     = "imap.gmail.com"

    def fetch_unseen(self) -> list[EmailMessage]:
        messages = []
        with MailBox(self.host).login(self.address, self.password) as mb:
            for msg in mb.fetch(AND(seen=False), mark_seen=False):
                body = msg.text or msg.html or ""
                messages.append(EmailMessage(
                    uid     = str(msg.uid),
                    sender  = msg.from_,
                    subject = msg.subject or "(kein Betreff)",
                    body    = body[:1000],
                    date    = str(msg.date),
                ))
        return messages

    def mark_seen(self, uid: str) -> None:
        with MailBox(self.host).login(self.address, self.password) as mb:
            mb.flag([uid], ["\\Seen"], True)

    def ensure_label_exists(self, mb, label: str) -> None:
        existing = [f.name for f in mb.folder.list()]
        if label not in existing:
            try:
                mb.folder.create(label)
            except Exception:
                pass

    def add_label(self, uid: str, label: str) -> None:
        with MailBox(self.host).login(self.address, self.password) as mb:
            self.ensure_label_exists(mb, label)
            mb.copy([uid], label)

    def add_label_and_archive(self, uid: str, label: str) -> None:
        with MailBox(self.host).login(self.address, self.password) as mb:
            self.ensure_label_exists(mb, label)
            mb.move([uid], label)

    def apply_label(self, uid: str, label: str, archive: bool = False) -> None:
        if archive:
            self.add_label_and_archive(uid, label)
        else:
            self.add_label(uid, label)
