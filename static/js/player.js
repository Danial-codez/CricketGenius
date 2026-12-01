
// CricketGenius - Player Performance Analysis

const playerForm = document.getElementById("playerForm");

const playerResults = document.getElementById("playerResults");


playerForm.addEventListener("submit", async function(event) {

    // Prevent page reload
    event.preventDefault();

    // Collect player statistics
    const playerData = {

        runs: document.getElementById("runs").value,

        balls_faced: document.getElementById("balls_faced").value,

        dismissals: document.getElementById("dismissals").value,

        wickets: document.getElementById("wickets").value,

        overs_bowled: document.getElementById("overs_bowled").value,

        runs_conceded: document.getElementById("runs_conceded").value

    };

    playerResults.textContent = "Analyzing player performance...";

    try {

        // Send data to Flask backend
        const response = await fetch("/analyze-player", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(playerData)

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        // Clear previous results
        playerResults.replaceChildren();

        // Display calculated metrics
        const heading = document.createElement("h3");
        heading.textContent = "Performance Metrics";

        playerResults.appendChild(heading);

        const metrics = data.metrics;

        const metricsList = document.createElement("ul");

        const metricNames = [
            ["Strike Rate", metrics.strike_rate],
            ["Batting Average", metrics.batting_average],
            ["Bowling Economy", metrics.economy]
        ];

        metricNames.forEach(function(metric) {

            const item = document.createElement("li");

            item.textContent = metric[0] + ": " + metric[1];

            metricsList.appendChild(item);

        });

        playerResults.appendChild(metricsList);

        // Display expert insights
        const insightsHeading = document.createElement("h3");

        insightsHeading.textContent = "Expert Insights";

        playerResults.appendChild(insightsHeading);

        if (data.insights.length === 0) {

            const message = document.createElement("p");

            message.textContent =
                "No specific performance insights were identified.";

            playerResults.appendChild(message);

        } else {

            data.insights.forEach(function(insight) {

                const card = document.createElement("div");

                card.className = "result-card";

                const category = document.createElement("h4");

                category.textContent = insight.category;

                const result = document.createElement("p");

                result.textContent = insight.result;

                const explanation = document.createElement("p");

                explanation.textContent =
                    "Reason: " + insight.explanation;

                card.appendChild(category);

                card.appendChild(result);

                card.appendChild(explanation);

                playerResults.appendChild(card);

            });

        }

    } catch (error) {

        playerResults.textContent = "Error: " + error.message;

    }

});
