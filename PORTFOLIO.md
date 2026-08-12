# Clinical Trial Match - Portfolio brief

**Repo:** [github.com/brivera2005/clinical-trial-match](https://github.com/brivera2005/clinical-trial-match)

## Elevator pitch

Explainable clinical-trial eligibility demo - score a synthetic patient against multiple trials with per-criterion pass/fail reasons from both structured data and clinical-note text rules.

## Skills demonstrated

- **Backend:** Python, FastAPI, composable rule evaluation, explainable scoring
- **Frontend:** Patient profile editor, trial result cards, inclusion/exclusion checklists
- **Domain:** Clinical research ops, eligibility criteria, ICD-10 / labs / narrative chart review
- **Engineering:** Declarative trial definitions separated from matcher and API

## Interview line

*"I built a trial-matching demo that scores patients against inclusion/exclusion criteria - each rule returns a human-readable pass/fail reason, mixing structured fields with note-based checks."*

## Run locally in 30 seconds

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8095
```

## Disclaimer

Synthetic patients and simplified rules. Not validated for clinical trial operations.
