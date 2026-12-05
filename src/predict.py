import sys
from src import rules, ml_model, scam_dna, llm_judge

NOTE = "Decision-support only. A low score does not prove a message is safe. Never share your PIN, OTP or password."

def level_for(score: int) -> str:
    return "high" if score >= 60 else "medium" if score >= 30 else "low"

def analyse(message: str, use_llm: bool = True) -> dict:
    r = rules.assess(message)
    ml = ml_model.ml_score(message)
    local = r["rule_score"]
    local = max(local, round(0.7 * local + 30 * ml))            # ML can raise, never lower, the rule score
    ml_only = False
    if ml >= 0.85 and local < 35:                                # wording strongly resembles known scams but no rule fired
        local, ml_only = 35, True
    score, llm = local, (llm_judge.judge(message) if use_llm else None)
    if llm:
        score = round(0.4 * local + 0.6 * llm["risk_score"])
        if local >= 60: score = max(score, 45)                   # a rule-high message is never silently cleared
    score = int(min(100, score))
    explanation = [f"{i['label'].capitalize()}: " + ", ".join(i["matched"][:3]) for i in r["indicators"] if i["category"] != "personal_number"] + [c.capitalize() for c in r["combos"]]
    if ml_only: explanation.append("Wording closely resembles known scam messages")
    advice = r["advice"]
    if llm:
        explanation = llm["warning_signs"] or explanation
        advice = llm["what_to_do"] or advice
    if not explanation: explanation = ["No known scam patterns were found."]
    return {"risk_score": score, "risk_level": level_for(score), "indicators": r["indicators"], "explanation": explanation, "what_to_do": advice,
            "similar_reports": scam_dna.find_similar_reports(message) if score >= 30 else [],   # only compare messages that are already flagged
            "engine": {"rule_score": r["rule_score"], "ml_pattern_score": round(ml, 3), "llm_used": bool(llm), "llm_category": llm["category"] if llm else None},
            "note": NOTE}

if __name__ == "__main__":
    import json
    print(json.dumps(analyse(" ".join(sys.argv[1:]) or input("Message: ")), indent=2))
