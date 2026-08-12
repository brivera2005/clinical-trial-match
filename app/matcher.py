from __future__ import annotations

from app.models import CriterionResult, MatchResponse, PatientProfile, TrialMatchResult
from app.trials import TRIALS


class TrialMatcher:
 def match(self, patient: PatientProfile) -> MatchResponse:
 pdata = patient.model_dump()
 results: list[TrialMatchResult] = []

 for trial in TRIALS:
 inclusion: list[CriterionResult] = []
 exclusion: list[CriterionResult] = []

 for crit in trial.criteria:
 passed, reason = crit.evaluate(pdata)
 item = CriterionResult(
 criterion_id=crit.criterion_id,
 label=crit.label,
 rule_type=crit.rule_type, # type: ignore[arg-type]
 passed=passed,
 reason=reason,
 )
 if crit.kind == "inclusion":
 inclusion.append(item)
 else:
 exclusion.append(item)

 inc_pass = sum(1 for c in inclusion if c.passed)
 exc_fail = sum(1 for c in exclusion if not c.passed)
 total = len(inclusion) + len(exclusion)
 score = round(100 * (inc_pass + (len(exclusion) - exc_fail)) / total, 1) if total else 0

 all_inc = all(c.passed for c in inclusion)
 no_exc = all(c.passed for c in exclusion)
 eligible = all_inc and no_exc

 if eligible:
 summary = f"Patient meets all inclusion criteria with no exclusion triggers - score {score}%."
 elif exc_fail:
 summary = f"Excluded on {exc_fail} criterion/criteria - score {score}% (informational)."
 else:
 missing = [c.label for c in inclusion if not c.passed]
 summary = f"Missing: {', '.join(missing[:2])}{'…' if len(missing) > 2 else ''} - score {score}%."

 results.append(
 TrialMatchResult(
 trial_id=trial.trial_id,
 trial_name=trial.name,
 phase=trial.phase,
 condition=trial.condition,
 match_score=score,
 eligible=eligible,
 inclusion=inclusion,
 exclusion=exclusion,
 summary=summary,
 )
 )

 results.sort(key=lambda r: (-r.match_score, -int(r.eligible)))
 return MatchResponse(patient=patient, trials=results)
