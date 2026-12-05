import re

PHONE_RE = re.compile(r"(?<!\d)(?:\+?256|0)\s?7\d[\s-]?\d{3}[\s-]?\d{3,4}(?!\d)")
URL_RE = re.compile(r"(?:https?://|www\.)\S+|\b(?:bit\.ly|tinyurl\.com|t\.co|goo\.gl|cutt\.ly)/\S*", re.I)

def normalise(text: str) -> str:
    text = (text or "").replace("\u2019", "'").replace("\u2018", "'")
    return re.sub(r"\s+", " ", text).strip()

def clean_text(text: str) -> str:
    """For ML/similarity: lowercase and replace volatile details with tokens."""
    t = normalise(text).lower()
    t = URL_RE.sub(" urltoken ", t)
    t = PHONE_RE.sub(" phonetoken ", t)
    t = re.sub(r"\d[\d,\.]*\s*k\b", " amounttoken ", t)
    t = re.sub(r"\d[\d,\.]*", " numtoken ", t)
    t = re.sub(r"[^a-z\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def mask_sensitive(text: str) -> str:
    """Remove phone numbers, emails and long digit strings before storing or sending text anywhere."""
    t = normalise(text)
    t = PHONE_RE.sub("[PHONE]", t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", t)
    t = re.sub(r"(?<![\d,])\d{7,}(?![\d,])", "[NUMBER]", t)
    return t
