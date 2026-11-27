function fillExample(text) {
  document.getElementById("symptoms").value = text;
}

function escapeHTML(text) {
  return String(text).replace(/[&<>"']/g, c => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#039;"
  }[c]));
}

function listHTML(items) {
  if (!items || !items.length) {
    return "<p>No additional information available.</p>";
  }
  return "<ul>" + items.map(x => `<li>${escapeHTML(x)}</li>`).join("") + "</ul>";
}

async function analyzeSymptoms() {
  const btn = document.getElementById("analyzeBtn");
  const symptoms = document.getElementById("symptoms").value.trim();

  if (!symptoms) {
    alert("Please describe your symptoms first.");
    return;
  }

  btn.disabled = true;
  btn.textContent = "Analyzing...";
  document.getElementById("result").classList.remove("hidden");

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        symptoms,
        age: document.getElementById("age").value,
        duration: document.getElementById("duration").value
      })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Request failed.");
    }

    document.getElementById("summary").textContent = data.summary || "";
    document.getElementById("causes").innerHTML = listHTML(data.possible_causes);
    document.getElementById("guidance").innerHTML = listHTML(data.guidance);
    document.getElementById("questions").innerHTML = listHTML(data.questions_to_consider);
    document.getElementById("care").textContent = data.when_to_seek_care || "";

    const box = document.getElementById("emergencyBox");

    if (data.emergency) {
      box.classList.remove("hidden");
      box.innerHTML =
        "<strong>🚨 Possible emergency warning sign</strong><br>" +
        "Entered symptoms include: " +
        escapeHTML((data.emergency_matches || []).join(", "));
    } else {
      box.classList.add("hidden");
    }

    const aiBox = document.getElementById("aiBox");
    const aiResponse = document.getElementById("aiResponse");

    if (data.ai_response) {
      aiBox.classList.remove("hidden");
      aiResponse.textContent = data.ai_response;
    } else {
      aiBox.classList.add("hidden");
    }

  } catch (error) {
    alert(error.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "Analyze symptoms";
  }
}
