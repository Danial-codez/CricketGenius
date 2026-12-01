
// CricketGenius - Cricket Rules Expert

const rulesForm = document.getElementById("rulesForm");

const ruleResults = document.getElementById("ruleResults");


rulesForm.addEventListener("submit", async function(event) {

    // Prevent page reload
    event.preventDefault();

    // Get selected rule
    const topic = document.getElementById("ruleTopic").value;

    ruleResults.textContent = "Searching cricket knowledge base...";

    try {

        // Send request to Flask
        const response = await fetch("/cricket-rule", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                topic: topic
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Rule search failed.");
        }

        // Clear previous result
        ruleResults.replaceChildren();

        // Create result card
        const card = document.createElement("div");

        card.className = "result-card";

        const heading = document.createElement("h3");

        heading.textContent = data.rule.name;

        const description = document.createElement("p");

        description.textContent = data.rule.description;

        const explanation = document.createElement("p");

        explanation.textContent =
            "Explanation: " + data.rule.explanation;

        card.appendChild(heading);

        card.appendChild(description);

        card.appendChild(explanation);

        ruleResults.appendChild(card);

    } catch (error) {

        ruleResults.textContent = "Error: " + error.message;

    }

});
