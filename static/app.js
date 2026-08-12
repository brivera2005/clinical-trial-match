const $ = (id) => document.getElementById(id);

function patientPayload() {
  return {
    patient_id: "WEB-" + Date.now().toString(36).slice(-5).toUpperCase(),
    age: +$("age").value,
    sex: $("sex").value,
    diagnosis_codes: $("codes").value.split(",").map((s) => s.trim()).filter(Boolean),
    medications: $("meds").value.split(",").map((s) => s.trim()).filter(Boolean),
    labs: {
      hba1c: +$("hba1c").value || undefined,
      egfr: +$("egfr").value || undefined,
    },
    clinical_notes: $("notes").value,
    ecog_status: $("ecog").value !== "" ? +$("ecog").value : null,
    prior_therapies: [],
  };
}

function fillForm(p) {
  $("age").value = p.age;
  $("sex").value = p.sex;
  $("ecog").value = p.ecog_status ?? "";
  $("codes").value = (p.diagnosis_codes || []).join(", ");
  $("meds").value = (p.medications || []).join(", ");
  $("hba1c").value = p.labs?.hba1c ?? "";
  $("egfr").value = p.labs?.egfr ?? "";
  $("notes").value = p.clinical_notes || "";
}

function critHtml(items) {
  return items
    .map(
      (c) => `
    <li class="crit-item ${c.passed ? "pass" : "fail"}">
      <div><strong>${c.label}</strong> <span class="tag">${c.rule_type}</span></div>
      <div class="reason">${c.passed ? "✓" : "✗"} ${c.reason}</div>
    </li>`
    )
    .join("");
}

function renderResults(data) {
  const el = $("results");
  if (!data.trials?.length) {
    el.innerHTML = '<p class="placeholder">No trials returned.</p>';
    return;
  }
  el.innerHTML = data.trials
    .map(
      (t) => `
    <article class="trial-card ${t.eligible ? "eligible" : ""}">
      <div class="trial-head">
        <div>
          <h3>${t.trial_name}</h3>
          <div class="trial-meta">${t.trial_id} · ${t.phase} · ${t.condition}</div>
        </div>
        <div class="score-pill ${t.eligible ? "eligible" : ""}">${t.match_score}%${t.eligible ? " · Eligible" : ""}</div>
      </div>
      <div class="trial-body">
        <p class="summary">${t.summary}</p>
        <div class="criteria-grid">
          <div class="crit-group">
            <h4>Inclusion criteria</h4>
            <ul class="crit-list">${critHtml(t.inclusion)}</ul>
          </div>
          <div class="crit-group">
            <h4>Exclusion criteria</h4>
            <ul class="crit-list">${critHtml(t.exclusion)}</ul>
          </div>
        </div>
      </div>
    </article>`
    )
    .join("");
}

async function runMatch() {
  const btn = $("matchBtn");
  btn.disabled = true;
  btn.textContent = "Matching…";
  try {
    const res = await fetch("/api/match", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(patientPayload()),
    });
    if (!res.ok) throw new Error(await res.text());
    renderResults(await res.json());
  } catch (err) {
    $("results").innerHTML = `<p class="placeholder">Error: ${err.message}</p>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "Run match";
  }
}

$("matchBtn").addEventListener("click", runMatch);
$("loadSample").addEventListener("click", async () => {
  const res = await fetch("/api/samples/patient");
  fillForm(await res.json());
});

fetch("/api/samples/patient")
  .then((r) => r.json())
  .then((p) => {
    fillForm(p);
    runMatch();
  })
  .catch(() => {});
