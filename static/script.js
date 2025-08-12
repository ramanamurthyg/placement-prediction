// static/script.js
function getInputValue(id) {
  const el = document.getElementById(id);
  return el ? el.value.trim() : "";
}

function showResult(text, color="#0f172a") {
  const result = document.getElementById("result");
  result.textContent = text;
  result.style.color = color;
  result.style.background = "transparent";
}

function disableButton(disabled=true) {
  const btn = document.getElementById("predict-btn");
  if (btn) btn.disabled = disabled;
}

async function predict() {
  disableButton(true);
  showResult("Predicting...");

  // Collect values
  const payload = {
    gender: getInputValue("gender"),
    ssc_p: getInputValue("ssc_p"),
    hsc_p: getInputValue("hsc_p"),
    degree_p: getInputValue("degree_p"),
    specialisation: getInputValue("specialisation"),
    workex: getInputValue("workex"),
    mba_p: getInputValue("mba_p"),
  };

  // Basic validation
  const numFields = ["ssc_p","hsc_p","degree_p","mba_p"];
  for (const f of numFields) {
    const v = payload[f];
    if (v === "" || isNaN(Number(v))) {
      showResult("Please enter valid numeric value for " + f, "#c23b3b");
      disableButton(false);
      return;
    }
    const n = Number(v);
    if (n < 0 || n > 100) {
      showResult(f + " must be between 0 and 100", "#c23b3b");
      disableButton(false);
      return;
    }
  }

  try {
    const res = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await res.json();

    if (!res.ok) {
      showResult("Error: " + (data.error || res.statusText), "#c23b3b");
      disableButton(false);
      return;
    }

    if (data.prediction === 1) {
      const prob = (data.probability !== null && data.probability !== undefined) ? ` (prob ${Math.round(data.probability*100)}%)` : "";
      showResult("✅ Placement Possible!" + prob, "#0b6b3a");
    } else if (data.prediction === 0) {
      const prob = (data.probability !== null && data.probability !== undefined) ? ` (prob ${(100 - Math.round(data.probability*100))}%)` : "";
      showResult("❌ Placement Not Likely" + prob, "#c23b3b");
    } else {
      showResult("⚠️ Unexpected response from server", "#c23b3b");
    }

  } catch (err) {
    showResult("Network / Server error: " + err.message, "#c23b3b");
  } finally {
    disableButton(false);
  }
}
