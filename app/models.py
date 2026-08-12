from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field


class PatientProfile(BaseModel):
    patient_id: str = "DEMO-001"
    age: int = Field(..., ge=0, le=120)
    sex: Literal["male", "female", "other"] = "female"
    diagnosis_codes: list[str] = Field(default_factory=list)
    medications: list[str] = Field(default_factory=list)
    labs: dict[str, float] = Field(default_factory=dict)
    clinical_notes: str = ""
    ecog_status: Optional[int] = Field(None, ge=0, le=4)
    prior_therapies: list[str] = Field(default_factory=list)


class CriterionResult(BaseModel):
    criterion_id: str
    label: str
    rule_type: Literal["structured", "text"]
    passed: bool
    reason: str


class TrialMatchResult(BaseModel):
    trial_id: str
    trial_name: str
    phase: str
    condition: str
    match_score: float
    eligible: bool
    inclusion: list[CriterionResult]
    exclusion: list[CriterionResult]
    summary: str


class MatchResponse(BaseModel):
    patient: PatientProfile
    trials: list[TrialMatchResult]
