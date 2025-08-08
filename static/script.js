document.getElementById("upload-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    const form = e.target;
    const formData = new FormData(form);
  
    const res = await fetch("/match/", {
      method: "POST",
      body: formData
    });
  
    const data = await res.json();
  
    const renderList = (arr, icon = "✅") =>
      arr.length ? arr.map(item => `<li>${icon} ${item}</li>`).join("") : "<li>None found</li>";
  
    const html = `
      <div class="result-block">
        <h2>🎯 Match Summary</h2>
        <p><strong>Score:</strong> ${data.similarity_score}</p>
        <p><strong>Status:</strong> <span class="${data.final_decision === "Shortlisted" ? "green" : "red"}">${data.final_decision}</span></p>
  
        <h3>🛠 Skills</h3>
        <ul>${renderList(data.extracted_skills)}</ul>
  
        <h3>💼 Projects</h3>
        <ul>${renderList(data.extracted_projects)}</ul>
  
        <h3>📄 Certificates</h3>
        <p class="${data.has_certificate ? "green" : "red"}">${data.has_certificate ? "✅ Found" : "❌ Missing"}</p>
  
        <h3>📊 Academic Marks</h3>
        <p class="${data.marks_ok ? "green" : "red"}">${data.marks_ok ? "✅ Meets threshold" : "❌ Below minimum"}</p>
  
        <h3>📌 Mandatory Skills Match</h3>
        <p class="${data.mandatory_skills_match ? "green" : "red"}">${data.mandatory_skills_match ? "✅ All matched" : "❌ Some missing"}</p>
  
        <h3>🌟 Optional Skills Matched</h3>
        <ul>${renderList(data.optional_skills_matched, "🔹")}</ul>
      </div>
    `;
  
    document.getElementById("result").innerHTML = html;
  });
  