function setOutput(text, isError = false) {
  const out = document.getElementById("output");
  out.textContent = text;
}

function setResult(message, status = "neutral") {
  const el = document.getElementById("result");
  el.classList.remove("approved", "rejected", "muted");
  if (status === "approved") el.classList.add("approved");
  else if (status === "rejected") el.classList.add("rejected");
  else el.classList.add("muted");
  el.textContent = message;
}

function formToPayload(form) {
  const fd = new FormData(form);
  const get = (k) => fd.get(k);

  return {
    Gender: get("Gender"),
    Married: get("Married"),
    Dependents: get("Dependents"),
    Education: get("Education"),
    Self_Employed: get("Self_Employed"),
    ApplicantIncome: Number(get("ApplicantIncome")),
    CoapplicantIncome: Number(get("CoapplicantIncome")),
    LoanAmount: Number(get("LoanAmount")),
    Loan_Amount_Term: Number(get("Loan_Amount_Term")),
    Credit_History: Number(get("Credit_History")),
    Property_Area: get("Property_Area"),
  };
}

async function callHealth() {
  setResult("Calling /health ...");
  setOutput("");
  const res = await fetch("/health");
  const data = await res.json();
  setResult("API is running.");
  setOutput(JSON.stringify(data, null, 2));
}

async function callPredict(payload) {
  setResult("Calling /predict ...");
  setOutput("");
  const res = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const text = await res.text();
  if (!res.ok) {
    setResult(`Error ${res.status}.`, "rejected");
    setOutput(text);
    return;
  }
  try {
    const data = JSON.parse(text);
    const pred = String(data.prediction ?? "").toUpperCase();
    const proba = data.probability_approved;

    if (pred === "Y") {
      const p = typeof proba === "number" ? ` (${(proba * 100).toFixed(1)}%)` : "";
      setResult(`Loan Approved${p}`, "approved");
    } else {
      const p = typeof proba === "number" ? ` (${(proba * 100).toFixed(1)}%)` : "";
      setResult(`Loan Not Approved${p}`, "rejected");
    }

    setOutput(JSON.stringify(data, null, 2));
  } catch {
    setResult("Prediction received.", "neutral");
    setOutput(text);
  }
}

document.getElementById("health-btn").addEventListener("click", () => {
  callHealth().catch((e) => {
    setResult("Health check failed.", "rejected");
    setOutput(String(e));
  });
});

document.getElementById("loan-form").addEventListener("submit", (e) => {
  e.preventDefault();
  const payload = formToPayload(e.target);
  callPredict(payload).catch((err) => {
    setResult("Request failed.", "rejected");
    setOutput(String(err));
  });
});

