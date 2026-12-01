
// CricketGenius - Match Analysis

const matchForm = document.getElementById("matchForm");

const resultsDiv = document.getElementById("analysisResults");


matchForm.addEventListener("submit", async function(event) {

    // Prevent normal page reload
    event.preventDefault();

    // Collect match information
    const matchData = {

        overs_remaining: document.getElementById("overs_remaining").value,

        required_run_rate: document.getElementById("required_run_rate").value,

        wickets_remaining: document.getElementById("wickets_remaining").value

    };

    resultsDiv.textContent = "Analyzing match...";

    try {

        // Send information to Flask backend
        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(matchData)

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        // Clear previous results
        resultsDiv.replaceChildren();

        const heading = document.createElement("h3");
        heading.textContent = "Expert Recommendations";
        resultsDiv.appendChild(heading);

        // Display recommendations
        if (data.recommendations.length === 0) {

            const message = document.createElement("p");
            message.textContent =
                "No matching strategy rules were found for this situation.";

            resultsDiv.appendChild(message);

        } else {

            data.recommendations.forEach(function(item) {

                const card = document.createElement("div");
                card.className = "result-card";

                const rule = document.createElement("h4");
                rule.textContent = "Rule " + item.rule_id;

                const recommendation = document.createElement("p");
                recommendation.textContent = item.recommendation;

                const explanation = document.createElement("p");
                explanation.textContent = "Reason: " + item.explanation;

                card.appendChild(rule);
                card.appendChild(recommendation);
                card.appendChild(explanation);

                resultsDiv.appendChild(card);

            });

        }

    } catch (error) {

        resultsDiv.textContent = "Error: " + error.message;

    }

});
