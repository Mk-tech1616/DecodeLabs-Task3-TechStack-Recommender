document.getElementById("recommend-btn").addEventListener("click", function () {
    const selectedSkills = [];

    document.querySelectorAll(".skill input:checked").forEach(skill => {
        selectedSkills.push(skill.value);
    });

    fetch("/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ skills: selectedSkills })
    })
    .then(response => response.json())
    .then(data => {
        const resultsBox = document.getElementById("results");
        const errorBox = document.getElementById("error");

        resultsBox.innerHTML = "";
        errorBox.innerText = "";

        if (!data.success) {
            errorBox.innerText = data.message;
            resultsBox.innerHTML = `<p class="empty">Please select skills to get recommendations.</p>`;
            return;
        }

        data.recommendations.forEach((item, index) => {
            const medal = index === 0 ? "🥇" : index === 1 ? "🥈" : "🥉";

            const card = document.createElement("div");
            card.className = "recommendation";

            card.innerHTML = `
                <h3>${medal} ${item.role}</h3>
                <p class="category">${item.category}</p>
                <p class="description">${item.description}</p>

                <div class="score-bar">
                    <div class="score-fill" style="width: ${item.score}%"></div>
                </div>

                <p class="score-text">Match Score: ${item.score}%</p>

                <div class="skill-tags">
                    ${item.skills.slice(0, 8).map(skill => `<span>${skill}</span>`).join("")}
                </div>
            `;

            resultsBox.appendChild(card);
        });
    });
});

document.getElementById("theme-toggle").addEventListener("click", function () {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        this.innerText = "☀️ Light Mode";
    } else {
        this.innerText = "🌙 Dark Mode";
    }
});