"""Honest evaluation. The held-out file data/test_messages.csv was written separately and never used for training.
NOTE: all data here is small and written by the project team. Real-world performance is unknown until tested on real, ethically sourced messages."""
import sys
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import precision_score, recall_score, f1_score
from src import ml_model, rules, scam_dna
from src.predict import analyse
from src.preprocessing import clean_text

def metrics(name, y, flag):
    y, flag = np.array(y), np.array(flag)
    tp = int(((y == 1) & (flag == 1)).sum()); fp = int(((y == 0) & (flag == 1)).sum())
    fn = int(((y == 1) & (flag == 0)).sum()); tn = int(((y == 0) & (flag == 0)).sum())
    print(f"{name:34s} scam recall {tp}/{tp+fn} | false alarms {fp}/{fp+tn} | precision {precision_score(y, flag, zero_division=0):.2f} | F1 {f1_score(y, flag, zero_division=0):.2f}")

def main():
    tr = pd.read_csv("data/messages.csv"); te = pd.read_csv("data/test_messages.csv")
    ytr, yte = (tr.label == "scam").astype(int), (te.label == "scam").astype(int)
    print(f"Train: {len(tr)} messages | Held-out test: {len(te)} messages (never used for training)\n")
    cv = cross_val_predict(ml_model.build_pipeline(), tr.text.map(clean_text), ytr, cv=StratifiedKFold(5, shuffle=True, random_state=1))
    metrics("ML only, 5-fold CV on train", ytr, cv)
    print("\n--- Held-out test ---")
    model = ml_model.train_and_save()
    metrics("ML only (>=0.5)", yte, model.predict(te.text.map(clean_text)))
    rs = [rules.assess(t)["rule_score"] for t in te.text]
    metrics("Rules only (medium or high, >=30)", yte, [s >= 30 for s in rs])
    res = [analyse(t, use_llm=False) for t in te.text]
    metrics("Combined (medium or high, >=30)", yte, [r["risk_score"] >= 30 for r in res])
    metrics("Combined (HIGH only, >=60)", yte, [r["risk_score"] >= 60 for r in res])
    print("\nMisses (scam scored low) and false alarms (legitimate scored medium/high):")
    for t, y, r in zip(te.text, yte, res):
        if y == 1 and r["risk_score"] < 30: print(f"  MISS   {r['risk_score']:3d} | {t[:95]}")
        if y == 0 and r["risk_score"] >= 30: print(f"  FALSE  {r['risk_score']:3d} | {t[:95]}")
    sc = [max([x["similarity"] for x in scam_dna.find_similar_reports(t, 1, 0.0)] or [0]) for t in te.text]  # raw similarity, before the risk gate
    s_sc, s_lg = np.array(sc)[yte == 1], np.array(sc)[yte == 0]
    print(f"\nScam DNA best-match similarity: scams median {np.median(s_sc):.2f}, legitimate median {np.median(s_lg):.2f}, "
          f"threshold {scam_dna.THRESHOLD}: scams matched {(s_sc >= scam_dna.THRESHOLD).sum()}/{len(s_sc)}, legit matched {(s_lg >= scam_dna.THRESHOLD).sum()}/{len(s_lg)}")

if __name__ == "__main__":
    sys.path.insert(0, ".")
    main()
