from dataclasses import dataclass

@dataclass(frozen=True)
class LabelAction:
    label: str
    archive: bool

LABEL_ACTIONS: dict[str, LabelAction] = {
    "Wichtig":      LabelAction(label="AEGIS/Wichtig",      archive=False),
    "Todo":         LabelAction(label="AEGIS/Todo",         archive=False),
    "Bewerbungen":  LabelAction(label="AEGIS/Bewerbungen",  archive=False),
    "Newsletter":   LabelAction(label="AEGIS/Newsletter",   archive=True),
    "Shopping":     LabelAction(label="AEGIS/Shopping",     archive=True),
    "Info":         LabelAction(label="AEGIS/Info",         archive=True),
    "Spam":         LabelAction(label="[Gmail]/Spam",       archive=True),
}
