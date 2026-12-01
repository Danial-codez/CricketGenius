
// CricketGenius - Match History

const historyResults = document.getElementById("historyResults");


async function loadMatchHistory() {

    try {

        const response = await fetch("/api/history");

        if (!response.ok) {
            throw new Error("Unable to retrieve match history.");
        }

        const history = await response.json();

        historyResults.replaceChildren();

        // Check whether history is empty
        if (history.length === 0) {

            const message = document.createElement("p");

            message.textContent = "No previous match analyses found.";

            historyResults.appendChild(message);

            return;
        }

        // Display each saved match
        history.forEach(function(match) {

            const card = document.createElement("div");

            card.className = "result-card";

            const heading = document.createElement("h3");

            heading.textContent = "Match Analysis #" + match.id;

            const type = document.createElement("p");

            type.textContent = "Match Type: " + match.match_type;

            const date = document.createElement("p");

            date.textContent = "Date: " + match.created_at;

            const factsHeading = document.createElement("h4");

            factsHeading.textContent = "Match Situation";

            const facts = document.createElement("p");

            facts.textContent =
                "Overs Remaining: " + match.match_data.overs_remaining +
                " | Required Run Rate: " + match.match_data.required_run_rate +
                " | Wickets Remaining: " + match.match_data.wickets_remaining;

            card.appendChild(heading);
            card.appendChild(type);
            card.appendChild(date);
            card.appendChild(factsHeading);
            card.appendChild(facts);

            const recommendationsHeading = document.createElement("h4");

            recommendationsHeading.textContent = "Recommendations";

            card.appendChild(recommendationsHeading);

            if (match.recommendations.length === 0) {

                const noRules = document.createElement("p");

                noRules.textContent = "No matching strategy rules were found.";

                card.appendChild(noRules);

            } else {

                match.recommendations.forEach(function(item) {

                    const recommendation = document.createElement("p");

                    recommendation.textContent =
                        item.rule_id + ": " + item.recommendation;

                    card.appendChild(recommendation);

                });

            }

            historyResults.appendChild(card);

        });

    } catch (error) {

        historyResults.textContent = "Error: " + error.message;

    }

}


// Load history when the page opens
loadMatchHistory();
