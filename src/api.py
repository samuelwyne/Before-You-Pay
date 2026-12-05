import csv, logging
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
from src.predict import analyse
from src.preprocessing import mask_sensitive
from src.scam_dna import CATEGORY_LABELS

log = logging.getLogger("before-you-pay")
app = FastAPI(title="Before You Pay AI Engine", version="0.3.0",
              description="Scam message risk assessment prototype. Decision support only, not a payment verification service.")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])  # tighten after the hackathon
USER_REPORTS = Path(__file__).resolve().parents[1] / "data" / "user_reports.csv"

class AnalysisRequest(BaseModel):
    message: str = Field(min_length=3, max_length=10000)
    @field_validator("message")
    @classmethod
    def strip_and_check(cls, v):
        v = v.strip()
        if len(v) < 3: raise ValueError("Please enter a valid message.")
        return v

class ReportRequest(AnalysisRequest):
    category: str = Field(default="other", max_length=40)

@app.get("/")
def home(): return {"project": "Before You Pay AI", "version": "0.3.0", "status": "running", "documentation": "/docs"}

@app.get("/health")
def health(): return {"status": "ok", "service": "before-you-pay-ai"}

@app.post("/analyse")
def analyse_message(payload: AnalysisRequest):
    try:
        return analyse(payload.message)
    except Exception:
        log.exception("Analysis failed")      # never log the message text
        raise HTTPException(status_code=500, detail="Analysis failed. Please try again.")

@app.post("/report")
def report_scam(payload: ReportRequest):
    """User-submitted scam report. Text is masked (phones, emails, long numbers) before it is stored. Grows Scam DNA."""
    cat = payload.category if payload.category in CATEGORY_LABELS else "other"
    new = not USER_REPORTS.exists()
    with open(USER_REPORTS, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["report_id", "text", "category"])
        w.writerow([f"U{datetime.now(timezone.utc):%Y%m%d%H%M%S%f}", mask_sensitive(payload.message), cat])
    return {"status": "received", "message": "Thank you. Your anonymised report helps protect others."}
