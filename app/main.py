from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.matcher import TrialMatcher
from app.models import MatchResponse, PatientProfile
from app.trials import TRIALS

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "static"
SAMPLES = ROOT / "samples"

app = FastAPI(
    title="Clinical Trial Match",
    description="Explainable patient-to-trial eligibility matcher (demo / portfolio).",
    version="1.0.0",
)

matcher = TrialMatcher()


@app.get("/api/health")
def health():
    return {"status": "ok", "trials": len(TRIALS)}


@app.get("/api/trials")
def list_trials():
    return [
        {
            "trial_id": t.trial_id,
            "name": t.name,
            "phase": t.phase,
            "condition": t.condition,
            "criteria_count": len(t.criteria),
        }
        for t in TRIALS
    ]


@app.get("/api/samples/patient")
def sample_patient():
    return json.loads((SAMPLES / "patient-profile.json").read_text(encoding="utf-8"))


@app.post("/api/match", response_model=MatchResponse)
def match_patient(patient: PatientProfile):
    return matcher.match(patient)


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
