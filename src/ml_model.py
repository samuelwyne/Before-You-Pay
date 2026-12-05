from pathlib import Path
import joblib, pandas as pd
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from src.preprocessing import clean_text

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "message_model.joblib"

def build_pipeline():
    feats = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=1)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True, min_df=2)),  # tolerant to spelling and Luganda/English mixing
    ])
    return Pipeline([("features", feats), ("clf", LogisticRegression(C=4.0, max_iter=2000, class_weight="balanced"))])

def load_training():
    df = pd.read_csv(ROOT / "data" / "messages.csv").dropna()
    return df["text"].astype(str).map(clean_text), (df["label"] == "scam").astype(int)

def train_and_save():
    X, y = load_training()
    model = build_pipeline().fit(X, y)
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    return model

_model = None
def get_model():
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else train_and_save()
    return _model

def ml_score(message: str) -> float:
    """Returns a 0..1 pattern-similarity score (NOT a calibrated probability)."""
    return float(get_model().predict_proba([clean_text(message)])[0][1])
