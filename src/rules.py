"""Transparent rule engine. Every flag points at words in the message. Clues, not proof."""
import re
from src.preprocessing import normalise, PHONE_RE

I = re.I
FEE = (r"(?:registration|activation|processing|clearance|release|facilitation|insurance|admin(?:istration)?|"
       r"verification|application|delivery|customs|transfer|medical|visa|uniform|booking|tax|bail|admission|legal|"
       r"ticket|agent|document(?:s)?(?: checking| processing)?)")
AMT = r"(?:ugx\s*|usd\s*|shs?\.?\s*)?\d[\d,\.]*\s*k?"

PATTERNS = {
 "advance_fee": [rf"\b{FEE}\s+(?:fees?|charges?|costs?|payments?|tax|deposit)\b", r"\b(?:pay|send)\s+(?:a|the)\s+(?:small\s+|refundable\s+)?(?:fee|deposit)\b",
                 r"\brefundable\s+deposit\b", r"\bfees?\s+first\b", r"\bpay\w*\s+(?:the\s+)?(?:delivery|clearance|customs)\b"],
 "payment_request": [rf"\b(?:pay|deposit)\s+{AMT}\b(?!\s*(?:through|via|at)\b)", rf"\bsend\s+{AMT}\s+(?:tax|fee|deposit|registration)\b"],
 "money_request": [rf"\bsend\s+(?:me\s+|us\s+|him\s+)?{AMT}\b", r"\bsend\s+(?:me\s+|us\s+)?money\b", rf"\bneed\s+{AMT}\b"],
 "pay_to_personal_number": [r"\b(?:to|on)\s+this\s+(?:new\s+|personal\s+)?(?:number|line|momo\s+(?:number|agent)|mobile\s+money\s+(?:number|agent))\b",
                            r"\bsend\s+to\s+0\d", r"\bpersonal\s+number\b", r"\bsend\s+(?:it\s+)?back\s+to\s+0?7"],
 "credential_request": [r"\b(?:share|give|send|provide|tell|enter|reply\s+with|replying\s+with|read(?:\s+me)?|type|confirm|re-?enter|update|verify\s+with)\b"
                        r"(?:\W+\w+){0,5}?\W+(?:your\s+|the\s+|old\s+|new\s+)?(?:pin|otp|password|passcode|one[- ]time\s+(?:code|password)|secret\s+(?:number|code)|(?:\d+[- ]?digit\s+)?code)\b",
                        r"\b(?:number|code)\s+(?:that\s+)?(?:came|sent|received)\s+(?:by|via|on|in)\s+(?:sms|your\s+phone)"],
 "verify_details": [r"\b(?:verify|confirm|update|re-?enter)\s+your\s+(?:details|account|identity|information|login|id)\b", r"\bre-?enter\s+your\s+details\b",
                    r"\bverify\s+your\s+details\b"],
 "account_threat": [r"\b(?:account|sim|line|wallet|card|number|nin|page|password)\b(?:\W+\w+){0,4}?\W+(?:is\s+|will\s+be\s+|has\s+been\s+|on\s+|will\s+)?"
                    r"(?:blocked|suspended|closed|deactivated|disconnected|frozen|deleted|cancelled|hold|compromised|seized|expire)\b",
                    r"\b(?:unusual|suspicious)\s+(?:activity|login)\b", r"\bused\s+abroad\b", r"\bsim\s+blocking\b", r"\bavoid\s+(?:closure|suspension|arrest)\b"],
 "mistaken_transfer": [r"\b(?:sent|send|transferred|transfer|deposited|received|typed)\b(?:\W+\w+){0,6}?\W+(?:by\s+mistake|in\s+error|wrongly|by\s+accident|accidentally)\b",
                       r"\bmistakenly\s+(?:sent|transferred)", r"\bby\s+wrong\s+number\b", r"\baccidentally\s+typed", r"\breverse\s+(?:the\s+|a\s+)?(?:wrong\s+|mistaken\s+)?transaction\b"],
 "family_emergency": [r"\b(?:i\s*am|i'm|we\s+are)\s+(?:\w+\s+){0,3}?(?:in\s+(?:big\s+)?(?:trouble|hospital|an?\s+accident|danger|jail)|stranded|arrested|stuck\s+at)\b",
                      r"\bthis\s+is\s+my\s+new\s+number\b", r"\blost\s+my\s+(?:phone|wallet)\b", r"\bmy\s+phone\s+is\s+off\b", r"\bhospital\s+bills?\b",
                      r"\bat\s+the\s+police\s+station\b", r"\bwallet\s+was\s+stolen\b"],
 "investment_scheme": [r"\b(?:double|triple|multiply|treble)\s+(?:your\s+|any\s+|the\s+)?(?:money|savings|amount|investment|it)\b", r"\bguaranteed\s+(?:\d+%\s+)?(?:\w+\s+)?(?:returns?|profit|win)\b",
                       r"\b\d{1,3}\s*%\s*(?:daily|weekly|monthly|per\s+(?:day|week|month)|back\s+every\s+month)", r"\bwe\s+guarantee\b", r"\bevery\s+month,?\s+guaranteed\b"],
 "prize_or_reward": [r"\byou\s+(?:have\s+)?(?:won|been\s+(?:selected|chosen|picked|awarded|shortlisted))\b", r"\b(?:has|have)\s+been\s+(?:selected|chosen|picked|awarded|shortlisted)\b",
                     r"\blucky\s+(?:draw|winner)\b", r"\bwinner\b", r"\bclaim\s+(?:your\s+|a\s+)?(?:prize|reward|gift|airtime|free)\b", r"\byou\s+are\s+(?:our|the)\s+\d+\w*\s+visitor\b",
                     r"\blottery\b", r"\bselected\s+for\s+(?:a\s+)?(?:\w+\s+){0,3}(?:grant|bonus|reward|scholarship)\b", r"\byou\s+are\s+selected\b"],
 "advance_loan": [r"\b(?:loan|grant|scholarship|bonus|refund|inheritance|reward)\b(?:\W+\w+){0,6}?\W+(?:is\s+|are\s+)?(?:approved|ready|available|pending|awaiting)\b",
                  r"\bapproved\s+for\s+(?:a\s+|an\s+)?(?:\w+\s+){0,2}(?:loan|grant)\b", r"\bwithout\s+collateral\b", r"\bunlock\s+your\s+(?:withdrawal|funds|balance|payment|frozen)\b",
                  r"\bwithdrawal\b.*\bunlock\b", r"\bunlock\s+payment\b", r"\bto\s+unlock\b"],
 "secrecy": [r"\b(?:don'?t|do\s+not|dont)\s+tell\s+(?:anyone|anybody|mum|mom|dad|mama|papa|him|her)\b", r"\bkeep\s+(?:this|it)\s+(?:a\s+)?(?:secret|between\s+us)\b"],
 "urgency": [r"\burgent(?:ly)?\b", r"\bimmediately\b", r"\bright\s+now\b", r"\basap\b", r"\bquickly\b", r"\blast\s+chance\b", r"\bfinal\s+warning\b", r"\bact\s+now\b",
             r"\bhurry\b", r"\bor\s+lose\b", r"\bor\s+it\s+will\b", r"\bor\s+your\s+(?:line|account|sim)\b", r"\bbefore\s+(?:noon|midnight)\b",
             r"\bwithin\s+(?:\d+|one|an?)\s+(?:minutes?|hours?)\b", r"\bin\s+one\s+hour\b", r"\bin\s+24\s+hours\b", r"\bexpires?\s+today\b", r"\bpay\s+now\b", r"\bnow\s*[.!]?\s*$"],
 "authority_claim": [r"\b(?:this\s+is|calling\s+from|i\s+am|i'm|from)\s+(?:an?\s+|the\s+)?(?:\w+\s+){0,2}(?:mtn|airtel|customer\s+care|bank|police|ura|nssf|bank\s+of\s+uganda|cyber\s+unit|umeme)\b",
                     r"\bcustomer\s+care\b", r"\bofficial:", r"\b(?:police|cyber)\s+(?:cyber\s+)?unit\b", r"\b(?:mtn|bank|ura|airtel)\s+notice\b", r"\bbank\s+alert\b"],
 "suspicious_link": [r"\bhttps?://\S+", r"\bwww\.\S+", r"\b(?:bit\.ly|tinyurl\.com|t\.co|goo\.gl|cutt\.ly)/\S*", r"\b[a-z0-9-]+\.(?:xyz|top|cf|tk|ml|ga|gq|info|cc|link|click)\b", r"\bclick\s+(?:here|this\s+link|the\s+link)\b"],
}
JOB = re.compile(r"\b(?:job|jobs|hiring|vacancy|recruit\w*|employment|interview|applicants?|contract|data\s+entry|work\s+from\s+home|driver|cleaners?|earn\b)", I)
REFUND = re.compile(r"\b(?:return|refund|send\s+(?:it\s+)?back|reverse)\b", I)
NEG = re.compile(r"\b(?:no|not|never|without|don'?t|do\s+not|free|won'?t|will\s+never)\b[^.!?]{0,25}$", I)

WEIGHTS = {"advance_fee": 30, "payment_request": 20, "money_request": 20, "pay_to_personal_number": 20, "credential_request": 40, "verify_details": 25,
           "account_threat": 20, "mistaken_transfer": 35, "family_emergency": 25, "investment_scheme": 35, "prize_or_reward": 20, "advance_loan": 15,
           "secrecy": 15, "urgency": 10, "authority_claim": 10, "suspicious_link": 15, "personal_number": 10}
CONDITIONAL = {"authority_claim", "personal_number"}   # only count alongside a money/credential/threat signal
LABELS = {"advance_fee": "asks for an upfront fee", "payment_request": "asks you to pay an amount", "money_request": "asks you to send money",
          "pay_to_personal_number": "asks for payment to a personal number", "credential_request": "asks for a PIN, OTP, password or code",
          "verify_details": "asks you to verify personal details", "account_threat": "threatens your account, SIM or card",
          "mistaken_transfer": "claims money was sent by mistake", "family_emergency": "emergency story asking for money",
          "investment_scheme": "promises guaranteed or doubled returns", "prize_or_reward": "claims you won or were selected",
          "advance_loan": "loan, grant or funds released after payment", "secrecy": "asks you to keep it secret", "urgency": "pressure to act quickly",
          "authority_claim": "claims to be an official or provider", "suspicious_link": "contains a link", "personal_number": "contains a personal mobile number"}
ADVICE = {"advance_fee": "Do not pay any fee to get a job, prize, loan or parcel. Genuine employers and lenders do not charge upfront.",
          "payment_request": "Do not send money until you have verified the request through an official channel.",
          "money_request": "If someone asks for money, call them on a number you already know before sending anything.",
          "pay_to_personal_number": "Businesses and officials do not ask you to pay to a personal mobile number.",
          "credential_request": "Never share your PIN, OTP or password with anyone, even if they say they are from your provider.",
          "verify_details": "Do not enter details through links in messages. Contact your provider using the official number or app.",
          "account_threat": "Contact your bank or provider using the number on their official website, card or app.",
          "mistaken_transfer": "Check your balance in your official mobile money menu or app. Do not send money back on request; ask your provider to reverse it.",
          "family_emergency": "Call the person on their usual number before sending money, even if the story sounds urgent.",
          "investment_scheme": "No genuine investment guarantees to double your money. Do not send money to individuals.",
          "prize_or_reward": "Real prizes do not ask you to pay first. Ignore it if you did not enter anything.",
          "advance_loan": "Do not pay to receive a loan, grant or funds. Verify the lender with the regulator.",
          "secrecy": "Scammers ask for secrecy. Talk to someone you trust before acting.",
          "urgency": "Slow down. Pressure to act quickly is a classic scam tactic.",
          "suspicious_link": "Do not tap links in unexpected messages. Type the official address yourself."}
DEFAULT_ADVICE = "If money or personal details are involved, verify through an official channel before acting."

def _find(category, text):
    hits = []
    for pat in PATTERNS[category]:
        for m in re.finditer(pat, text, I | re.M):
            before = text[max(0, m.start() - 30):m.start()]
            if category in {"credential_request", "advance_fee", "payment_request", "prize_or_reward"} and NEG.search(before):
                continue
            hits.append(m.group(0).strip())
    uniq = list(dict.fromkeys(hits))
    return [h for h in uniq if not any(h != o and h.lower() in o.lower() for o in uniq)]

def assess(message: str) -> dict:
    text = normalise(message)
    found = {c: h for c in PATTERNS if (h := _find(c, text))}
    payment_like = {"advance_fee", "payment_request", "money_request", "pay_to_personal_number"}
    signal = set(found) & (payment_like | {"credential_request", "account_threat", "verify_details", "mistaken_transfer", "investment_scheme"})
    if signal and PHONE_RE.search(re.sub(r"(?<=\d)[\s-](?=\d)", "", text)):
        found["personal_number"] = ["mobile number in message"]
    if "authority_claim" in found and not signal:
        del found["authority_claim"]
    d = set(found)
    score = sum(WEIGHTS[c] for c in d)
    combos = []
    def bonus(cond, pts, why):
        nonlocal score
        if cond: score += pts; combos.append(why)
    bonus({"credential_request", "account_threat"} <= d, 15, "asks for secret codes while threatening your account")
    bonus({"advance_fee", "prize_or_reward"} <= d, 10, "prize that requires a fee")
    bonus(bool(d & {"advance_fee", "payment_request", "money_request"}) and bool(JOB.search(text)), 25, "asks for money in connection with a job")
    bonus("mistaken_transfer" in d and bool(REFUND.search(text)), 15, "asks you to return money sent 'by mistake'")
    bonus("family_emergency" in d and bool(d & (payment_like)), 20, "emergency story asking for money")
    bonus("advance_loan" in d and bool(d & {"advance_fee", "payment_request", "money_request"}), 15, "funds released only after you pay")
    bonus("credential_request" in d and "suspicious_link" in d, 10, "asks for secret codes through a link")
    score = min(100, score)
    ordered = sorted(d, key=lambda c: -WEIGHTS[c])
    return {"rule_score": score, "categories": ordered, "matches": {c: found[c] for c in ordered}, "combos": combos,
            "indicators": [{"category": c, "label": LABELS[c], "matched": found[c]} for c in ordered],
            "advice": [ADVICE[c] for c in ordered if c in ADVICE and c not in {"urgency"}][:4] or [DEFAULT_ADVICE]}
