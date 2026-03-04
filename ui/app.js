/**
 * UI Controller for LoanFlow (Bootstrap Edition)
 */

// --- Form Management ---

function formToPayload(form) {
  const fd = new FormData(form);
  const get = (k) => fd.get(k);

  return {
    person_age: Number(get("person_age")),
    person_gender: get("person_gender"),
    person_education: get("person_education"),
    person_income: Number(get("person_income")),
    person_emp_exp: Number(get("person_emp_exp")),
    person_home_ownership: get("person_home_ownership"),
    loan_amnt: Number(get("loan_amnt")),
    loan_intent: get("loan_intent"),
    loan_int_rate: Number(get("loan_int_rate")),
    loan_percent_income: Number(get("loan_percent_income")),
    cb_person_cred_hist_length: Number(get("cb_person_cred_hist_length")),
    credit_score: Number(get("credit_score")),
    previous_loan_defaults_on_file: get("previous_loan_defaults_on_file"),
  };
}

async function handleApplication(event) {
  event.preventDefault();
  const form = event.target;
  const submitBtn = form.querySelector('button[type="submit"]');
  if (!submitBtn) return;

  const originalText = submitBtn.innerHTML;

  try {
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Processing...';

    const payload = formToPayload(form);

    const res = await fetch("/calculate_approval_status", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      const errText = await res.text();
      throw new Error(`Server returned ${res.status}: ${errText}`);
    }

    const result = await res.json();

    // Save result and original payload for display on success page
    sessionStorage.setItem('loan_result', JSON.stringify(result));
    sessionStorage.setItem('loan_payload', JSON.stringify(payload));

    // Redirect to success page
    window.location.href = 'success.html';

  } catch (error) {
    console.error("Prediction failed:", error);
    alert("Something went wrong with your application. Please check the console for details.");
  } finally {
    submitBtn.disabled = false;
    submitBtn.innerHTML = originalText;
  }
}

// --- Results Display Logic ---

function displayResults() {
  const resultJson = sessionStorage.getItem('loan_result');
  const payloadJson = sessionStorage.getItem('loan_payload');

  if (!resultJson || !payloadJson) {
    const statusTitle = document.getElementById('status-title');
    const statusDesc = document.getElementById('status-desc');
    if (statusTitle) statusTitle.textContent = "No Application Found";
    if (statusDesc) statusDesc.textContent = "We couldn't find any recent application data.";
    return;
  }

  const result = JSON.parse(resultJson);
  const payload = JSON.parse(payloadJson);

  const isApproved = String(result.prediction) === '1' || result.prediction === 1;

  // Update visuals
  const statusIcon = document.getElementById('status-icon');
  const statusTitle = document.getElementById('status-title');
  const statusDesc = document.getElementById('status-desc');
  const resStatus = document.getElementById('res-status');

  if (isApproved) {
    if (statusIcon) {
      statusIcon.innerHTML = '✅';
      statusIcon.className = 'display-1 mb-4 text-success';
    }
    if (statusTitle) statusTitle.textContent = "Congratulations! Approved";
    if (statusDesc) statusDesc.textContent = "Your loan application has been pre-approved by our AI system.";
    if (resStatus) {
      resStatus.textContent = 'Approved';
      resStatus.className = 'fw-bold text-success';
    }
  } else {
    if (statusIcon) {
      statusIcon.innerHTML = '❌';
      statusIcon.className = 'display-1 mb-4 text-danger';
    }
    if (statusTitle) statusTitle.textContent = "Application Not Approved";
    if (statusDesc) statusDesc.textContent = "Based on our model, we cannot approve this loan request at this time.";
    if (resStatus) {
      resStatus.textContent = 'Not Approved';
      resStatus.className = 'fw-bold text-danger';
    }
  }

  // Display prediction score
  const prob = result.probability_approved;
  const resScore = document.getElementById('res-score');
  if (resScore) resScore.textContent = typeof prob === 'number' ? `${(prob * 100).toFixed(1)}%` : 'N/A';
}

// --- Initialization ---

function init() {
  const loanForm = document.getElementById("loan-form");
  if (loanForm) {
    loanForm.addEventListener("submit", handleApplication);
  }

  // Check if we are on the success page
  if (document.getElementById('status-icon')) {
    displayResults();
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  init();
}
