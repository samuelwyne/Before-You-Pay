from src.rules import assess
from src.predict import analyse
from src.llm_judge import parse_response
from src.preprocessing import mask_sensitive

def lvl(t): return analyse(t, use_llm=False)["risk_level"]

def test_job_fee_is_high():
    assert lvl("You have been selected for a job. Pay UGX 50,000 registration fee on 0772123456 today or lose the offer.") == "high"

def test_pin_request_is_high():
    assert lvl("Your MTN MoMo account is blocked. Give your PIN to unlock it.") == "high"

def test_otp_delivery_message_is_not_flagged():
    assert lvl("Your OTP is 482913. Do not share it with anyone.") == "low"

def test_warning_not_to_share_is_not_flagged():
    assert lvl("Beware of fraud: MTN will never ask for your PIN. Do not share it with anyone.") == "low"

def test_footprint_is_not_otp():
    assert assess("Please check the footprint report")["rule_score"] == 0

def test_no_fee_interview_is_low():
    assert lvl("Your interview is on Tuesday at 10am. No fees are required.") == "low"

def test_low_score_note_warns():
    assert "does not prove" in analyse("See you tomorrow", use_llm=False)["note"]

def test_llm_parser_handles_noise_and_bad_json():
    ok = parse_response('Sure! {"risk_score": 91, "category": "job_fee", "warning_signs": ["a"], "what_to_do": ["b"]}')
    assert ok["risk_score"] == 91 and parse_response("not json") is None

def test_masking_removes_phone_numbers():
    assert "0772123456" not in mask_sensitive("Send to 0772123456 now")
