"""Scam DNA: similarity to previously reported scam patterns. Similarity is not proof of the same author."""
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.preprocessing import clean_text

ROOT = Path(__file__).resolve().parents[1]
REPORT_FILES = [ROOT / "data" / "reports.csv", ROOT / "data" / "user_reports.csv"]
THRESHOLD = 0.30
CATEGORY_LABELS = {"job_fee": "job-fee scam", "prize_advance_fee": "prize / advance-fee scam", "otp_pin_theft": "PIN / OTP theft",
    "account_phishing": "account phishing", "wrong_transfer": "'sent by mistake' scam", "family_emergency": "fake family emergency",
    "investment_doubling": "money-doubling scheme", "loan_fee": "fake loan fee", "parcel_customs": "fake parcel / customs fee",
    "scholarship_visa": "scholarship / visa fee scam", "impersonation_agent": "fake agent / provider", "authority_threat": "fake authority threat",
    "romance_gift": "romance / gift-box scam", "sim_threat": "SIM-blocking threat", "fake_utility": "fake utility disconnection"}
_cache = {"sig": None, "vec": None, "mat": None, "df": None}

def _load():
    sig = tuple((p.exists() and p.stat().st_mtime) for p in REPORT_FILES)
    if _cache["sig"] != sig:
        frames = [pd.read_csv(p) for p in REPORT_FILES if p.exists()]
        df = pd.concat(frames, ignore_index=True).dropna(subset=["text"]).reset_index(drop=True)
        vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        mat = vec.fit_transform(df["text"].astype(str).map(clean_text))
        _cache.update(sig=sig, vec=vec, mat=mat, df=df)
    return _cache

def find_similar_reports(message: str, top_k: int = 3, threshold: float = THRESHOLD) -> list:
    c = _load()
    sims = cosine_similarity(c["vec"].transform([clean_text(message)]), c["mat"]).ravel()
    out = []
    for i in sims.argsort()[::-1][:top_k]:
        if sims[i] < threshold: break
        row = c["df"].iloc[int(i)]
        cat = str(row["category"])
        out.append({"report_id": str(row["report_id"]), "category": cat,
                    "category_label": CATEGORY_LABELS.get(cat, cat.replace("_", " ")), "similarity": round(float(sims[i]), 3)})
    return out
