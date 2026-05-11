SENDER_RULES: list[tuple[str, str | None]] = [
    ("casino",              "Spam"),
    ("gewinner",            "Spam"),
    ("winner",              "Spam"),
    ("linkedin.com",        "Bewerbungen"),
    ("linked.in",           "Bewerbungen"),
    ("indeed.com",          "Bewerbungen"),
    ("glassdoor.com",       "Bewerbungen"),
    ("xing.com",            "Bewerbungen"),
    ("workday.com",         "Bewerbungen"),
    ("workdayjobs.com",     "Bewerbungen"),
    ("myworkday.com",       "Bewerbungen"),
    ("stepstone.de",        "Bewerbungen"),
    ("jobs.de",             "Bewerbungen"),
    ("temu.com",            "Shopping"),
    ("amazon.de",           "Shopping"),
    ("amazon.com",          "Shopping"),
    ("ebay.de",             "Shopping"),
    ("dhl.de",              "Shopping"),
    ("hermes-world.com",    "Shopping"),
    ("dpd.de",              "Shopping"),
    ("ups.com",             "Shopping"),
    ("shop@",               "Shopping"),
    ("bestellung@",         "Shopping"),
    ("microsoft.com",       None),
    ("microsoftonline.com", None),
    ("office.com",          None),
    ("azure.com",           None),
    ("noreply@",            "Newsletter"),
    ("no-reply@",           "Newsletter"),
    ("newsletter@",         "Newsletter"),
    ("marketing@",          "Newsletter"),
]

def check_sender(sender: str) -> str | None:
    sender_lower = sender.lower()
    for pattern, kategorie in SENDER_RULES:
        if pattern in sender_lower:
            return kategorie
    return None
