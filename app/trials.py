from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class Criterion:
 criterion_id: str
 label: str
 rule_type: str # structured | text
 kind: str # inclusion | exclusion
 evaluate: Callable # (patient dict) -> tuple[bool, str]


@dataclass
class TrialDefinition:
 trial_id: str
 name: str
 phase: str
 condition: str
 criteria: list[Criterion]


def _has_code(codes: list[str], *targets: str) -> bool:
 upper = {c.upper() for c in codes}
 return any(t.upper() in upper for t in targets)


def _note_contains(notes: str, *phrases: str) -> bool:
 lower = notes.lower()
 return any(p.lower() in lower for p in phrases)


def _lab(patient: dict, key: str) -> float | None:
 return patient.get("labs", {}).get(key)


TRIALS: list[TrialDefinition] = [
 TrialDefinition(
 trial_id="NCT-HEART-042",
 name="SGLT2i in Heart Failure with Preserved EF",
 phase="Phase III",
 condition="Heart Failure (HFpEF)",
 criteria=[
 Criterion(
 "INC-AGE",
 "Age 40 - 85 years",
 "structured",
 "inclusion",
 lambda p: (40 <= p["age"] <= 85, f"Age {p['age']} is within 40 - 85" if 40 <= p["age"] <= 85 else f"Age {p['age']} outside 40 - 85"),
 ),
 Criterion(
 "INC-DX",
 "Diagnosis of HFpEF (I50.3)",
 "structured",
 "inclusion",
 lambda p: (
 _has_code(p["diagnosis_codes"], "I50.3", "I50.30"),
 "HFpEF diagnosis present" if _has_code(p["diagnosis_codes"], "I50.3", "I50.30") else "No HFpEF ICD-10 code found",
 ),
 ),
 Criterion(
 "INC-EF",
 "Clinical note documents LVEF ≥ 50%",
 "text",
 "inclusion",
 lambda p: (
 _note_contains(p["clinical_notes"], "lvef 50", "lvef ≥ 50", "lvef >= 50", "preserved ef", "hfpef"),
 "Note documents preserved ejection fraction" if _note_contains(p["clinical_notes"], "lvef", "preserved ef", "hfpef") else "LVEF ≥ 50% not documented in note",
 ),
 ),
 Criterion(
 "EXC-T1D",
 "Type 1 diabetes mellitus",
 "structured",
 "exclusion",
 lambda p: (
 not _has_code(p["diagnosis_codes"], "E10.9", "E10"),
 "No Type 1 DM code" if not _has_code(p["diagnosis_codes"], "E10.9", "E10") else "Type 1 diabetes exclusion met",
 ),
 ),
 Criterion(
 "EXC-CKD",
 "eGFR < 30 mL/min",
 "structured",
 "exclusion",
 lambda p: (
 (_lab(p, "egfr") is None or _lab(p, "egfr") >= 30),
 f"eGFR {_lab(p, 'egfr')} acceptable" if (_lab(p, "egfr") is None or _lab(p, "egfr") >= 30) else f"eGFR {_lab(p, 'egfr')} below 30 - excluded",
 ),
 ),
 ],
 ),
 TrialDefinition(
 trial_id="NCT-ONCO-118",
 name="PD-L1 Inhibitor in Advanced NSCLC",
 phase="Phase II",
 condition="Non-Small Cell Lung Cancer",
 criteria=[
 Criterion(
 "INC-AGE",
 "Age ≥ 18 years",
 "structured",
 "inclusion",
 lambda p: (p["age"] >= 18, f"Age {p['age']} ≥ 18"),
 ),
 Criterion(
 "INC-DX",
 "NSCLC diagnosis (C34.x)",
 "structured",
 "inclusion",
 lambda p: (
 _has_code(p["diagnosis_codes"], "C34.90", "C34.9", "C34"),
 "NSCLC code present" if _has_code(p["diagnosis_codes"], "C34.90", "C34.9", "C34") else "No NSCLC ICD-10 code",
 ),
 ),
 Criterion(
 "INC-ECOG",
 "ECOG performance status 0 - 1",
 "structured",
 "inclusion",
 lambda p: (
 p.get("ecog_status") is not None and p["ecog_status"] <= 1,
 f"ECOG {p.get('ecog_status')} acceptable" if (p.get("ecog_status") is not None and p["ecog_status"] <= 1) else "ECOG must be 0 - 1",
 ),
 ),
 Criterion(
 "INC-PDL1",
 "Note mentions PD-L1 ≥ 1% or biomarker positive",
 "text",
 "inclusion",
 lambda p: (
 _note_contains(p["clinical_notes"], "pd-l1", "pdl1", "pd l1"),
 "PD-L1 documented" if _note_contains(p["clinical_notes"], "pd-l1", "pdl1") else "PD-L1 status not found in note",
 ),
 ),
 Criterion(
 "EXC-BRAIN",
 "Active untreated brain metastases",
 "text",
 "exclusion",
 lambda p: (
 not _note_contains(p["clinical_notes"], "brain metastases", "cns metastases"),
 "No active brain mets documented" if not _note_contains(p["clinical_notes"], "brain metastases", "cns metastases") else "Brain metastases noted - excluded",
 ),
 ),
 ],
 ),
 TrialDefinition(
 trial_id="NCT-DM-207",
 name="GLP-1 RA Cardiovascular Outcomes in T2DM",
 phase="Phase IV",
 condition="Type 2 Diabetes Mellitus",
 criteria=[
 Criterion(
 "INC-AGE",
 "Age 30 - 75 with T2DM",
 "structured",
 "inclusion",
 lambda p: (
 30 <= p["age"] <= 75 and _has_code(p["diagnosis_codes"], "E11.9", "E11"),
 "Age and T2DM criteria met" if (30 <= p["age"] <= 75 and _has_code(p["diagnosis_codes"], "E11.9", "E11")) else "Age or T2DM diagnosis missing",
 ),
 ),
 Criterion(
 "INC-A1C",
 "HbA1c 7.0 - 10.5%",
 "structured",
 "inclusion",
 lambda p: (
 _lab(p, "hba1c") is not None and 7.0 <= _lab(p, "hba1c") <= 10.5,
 f"HbA1c {_lab(p, 'hba1c')}% in range" if (_lab(p, "hba1c") is not None and 7.0 <= _lab(p, "hba1c") <= 10.5) else f"HbA1c {_lab(p, 'hba1c')} outside 7.0 - 10.5%",
 ),
 ),
 Criterion(
 "INC-CVD",
 "Established ASCVD or high CV risk per note",
 "text",
 "inclusion",
 lambda p: (
 _note_contains(p["clinical_notes"], "ascvd", "coronary", "mi", "stroke", "cardiovascular risk"),
 "CV risk documented" if _note_contains(p["clinical_notes"], "ascvd", "coronary", "cardiovascular") else "ASCVD / high CV risk not documented",
 ),
 ),
 Criterion(
 "EXC-GLP1",
 "Current GLP-1 RA use",
 "structured",
 "exclusion",
 lambda p: (
 not any("semaglutide" in m.lower() or "liraglutide" in m.lower() or "glp-1" in m.lower() for m in p.get("medications", [])),
 "Not on GLP-1 RA" if not any("semaglutide" in m.lower() for m in p.get("medications", [])) else "Already on GLP-1 RA - excluded",
 ),
 ),
 ],
 ),
 TrialDefinition(
 trial_id="NCT-RA-033",
 name="JAK Inhibitor in Moderate Rheumatoid Arthritis",
 phase="Phase III",
 condition="Rheumatoid Arthritis",
 criteria=[
 Criterion(
 "INC-AGE",
 "Age 18 - 75 years",
 "structured",
 "inclusion",
 lambda p: (18 <= p["age"] <= 75, f"Age {p['age']} within 18 - 75"),
 ),
 Criterion(
 "INC-DX",
 "RA diagnosis (M06.x / M05.x)",
 "structured",
 "inclusion",
 lambda p: (
 _has_code(p["diagnosis_codes"], "M06.9", "M05.9", "M06", "M05"),
 "RA diagnosis present" if _has_code(p["diagnosis_codes"], "M06.9", "M05.9") else "No RA ICD-10 code",
 ),
 ),
 Criterion(
 "INC-MTX",
 "Inadequate response to methotrexate per note",
 "text",
 "inclusion",
 lambda p: (
 _note_contains(p["clinical_notes"], "methotrexate", "mtx") and _note_contains(p["clinical_notes"], "inadequate", "failed", "insufficient"),
 "MTX inadequate response documented" if _note_contains(p["clinical_notes"], "methotrexate", "inadequate") else "MTX failure not documented",
 ),
 ),
 Criterion(
 "EXC-TB",
 "Active tuberculosis or untreated latent TB",
 "text",
 "exclusion",
 lambda p: (
 not _note_contains(p["clinical_notes"], "active tuberculosis", "latent tb positive"),
 "No TB exclusion" if not _note_contains(p["clinical_notes"], "active tuberculosis") else "TB concern documented - excluded",
 ),
 ),
 Criterion(
 "EXC-JAK",
 "Prior JAK inhibitor therapy",
 "structured",
 "exclusion",
 lambda p: (
 not any("tofacitinib" in t.lower() or "baricitinib" in t.lower() or "jak" in t.lower() for t in p.get("prior_therapies", [])),
 "No prior JAK inhibitor" if True else "Prior JAK use",
 ),
 ),
 ],
 ),
]
