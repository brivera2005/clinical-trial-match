# Clinical Trial Match

**Explainable patient-to-trial eligibility matcher** combining structured fields (ICD-10, labs, meds) with narrative clinical-note rules.

![Python](https://img.shields.io/badge/Python-3.11+-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green) ![License](https://img.shields.io/badge/License-MIT-lightgrey)

## What it does

- Matches a **synthetic patient profile** against **4 demo trials** (HFpEF, NSCLC, T2DM, RA)
- Evaluates **inclusion and exclusion criteria** with pass/fail reasons
- Computes an **explainable match score** per trial
- Supports **structured rules** (age, codes, labs) and **text rules** (note keyword / phrase checks)

> **Demo only** - simplified eligibility logic, not for real trial enrollment.

## Quick start (Windows)

```powershell
cd C:\Users\brive\Projects\clinical-trial-match
.\run.ps1
```

Open **http://127.0.0.1:8095**

### Manual setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8095
```

## API

| Endpoint | Description |
|----------|-------------|
| `GET /` | Matcher UI |
| `GET /api/health` | Health check |
| `GET /api/trials` | Trial catalog summary |
| `GET /api/samples/patient` | Sample patient JSON |
| `POST /api/match` | Run eligibility match |

## Project structure

```
app/
 main.py FastAPI app
 matcher.py Scoring engine
 trials.py Trial + criterion definitions
 models.py Pydantic schemas
static/ Patient form + results UI
samples/ Demo patient and trial catalog
```

See **[PORTFOLIO.md](./PORTFOLIO.md)** for interview talking points.

## License

MIT - see [LICENSE](./LICENSE)
