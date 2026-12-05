# Before You Pay: AI Engine v2

Hybrid scam-message risk engine for Uganda. Decision support only, not a payment verification service.

## How it works
1. **Rule engine** (`src/rules.py`): transparent patterns for upfront fees, PIN/OTP requests, "sent by mistake" transfers, family-emergency stories, money-doubling schemes, fake provider/police/tax messages, links, urgency and secrecy. Handles negation ("never share your PIN", "no fee") and whole-word matching.
2. **ML model** (`src/ml_model.py`): TF-IDF (words + character n-grams) with logistic regression. It can raise but never lower a rule score.
3. **Scam DNA** (`src/scam_dna.py`): similarity to reported scam patterns, shown only for messages already flagged. Similarity is not proof of the same author.
4. **Optional LLM second opinion** (`src/llm_judge.py`): enabled only if `ANTHROPIC_API_KEY` is set. Masks phone numbers before sending. Fails safe to the local engine. Not tested offline here; test it with your key before relying on it.

Output: `risk_score`, `risk_level` (low / medium / high), `indicators`, `explanation`, `what_to_do`, `similar_reports`, `engine`.

## Run (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.train
python -m src.evaluate
python -m pytest
python -m src.predict "Pay UGX 50,000 registration fee to secure your job"
uvicorn src.api:app --host 0.0.0.0 --port 8000 --reload
```
Optional LLM layer: `$env:ANTHROPIC_API_KEY="your-key"` (set `BYP_LLM_MODEL` to change model, `BYP_USE_LLM=0` to disable).
Android emulator reaches the API at `http://10.0.2.2:8000/analyse`.

## Honest limits
- Training data (120) and test data (50) are small and were written by the project team, not collected from real victims. Rules and test messages share an author, so scores are optimistic.
- Scam DNA has only 24 seed reports. Grow it with real, anonymised reports (`POST /report`, text is masked before saving).
- Luganda is not yet supported by the local engine. Add reviewed examples to `data/luganda_review.csv` (native speaker review required) before using them.
- Never claim "X% accurate". Say: "prototype, small dataset, we measure scam recall and false alarms".
- Never ask for or store PINs, OTPs or passwords.
