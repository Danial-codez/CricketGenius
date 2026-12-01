
// CricketGenius - Knowledge Base Editor

const ruleForm = document.getElementById("ruleForm");

const rulesList = document.getElementById("rulesList");

const ruleMessage = document.getElementById("ruleMessage");

const formHeading = document.getElementById("formHeading");

const saveRuleButton = document.getElementById("saveRuleButton");

const cancelEditButton = document.getElementById("cancelEditButton");

let editingRuleId = null;


// Condition fields supported by our inference engine
const conditionFields = [
    "overs_remaining_max",
    "overs_remaining_min",
    "required_run_rate_max",
    "required_run_rate_min",
    "wickets_remaining_max",
    "wickets_remaining_min"
];


// Load and display all rules
async function loadRules() {

    try {

        const response = await fetch("/api/rules");

        if (!response.ok) {
            throw new Error("Unable to load rules.");
        }

        const rules = await response.json();

        rulesList.replaceChildren();

        if (rules.length === 0) {

            rulesList.textContent = "No rules found in the knowledge base.";

            return;
        }

        rules.forEach(function(rule) {

            const card = document.createElement("div");

            card.className = "result-card";

            const heading = document.createElement("h3");
            heading.textContent = rule.id + " - " + rule.description;

            const recommendation = document.createElement("p");
            recommendation.textContent =
                "Recommendation: " + rule.recommendation;

            const explanation = document.createElement("p");
            explanation.textContent =
                "Explanation: " + rule.explanation;

            const conditions = document.createElement("p");
            conditions.textContent =
                "Conditions: " + JSON.stringify(rule.conditions);

            const editButton = document.createElement("button");
            editButton.textContent = "Edit";

            editButton.addEventListener("click", function() {
                editRule(rule);
            });

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.style.marginLeft = "10px";

            deleteButton.addEventListener("click", function() {
                removeRule(rule.id);
            });

            card.appendChild(heading);
            card.appendChild(recommendation);
            card.appendChild(explanation);
            card.appendChild(conditions);
            card.appendChild(editButton);
            card.appendChild(deleteButton);

            rulesList.appendChild(card);

        });

    } catch (error) {

        rulesList.textContent = "Error: " + error.message;

    }

}


// Collect information from the form
function collectRuleData() {

    const description = document.getElementById("description").value.trim();

    const recommendation =
        document.getElementById("recommendation").value.trim();

    const explanation =
        document.getElementById("explanation").value.trim();

    const conditions = {};

    conditionFields.forEach(function(field) {

        const value = document.getElementById(field).value;

        if (value !== "") {
            conditions[field] = Number(value);
        }

    });

    if (Object.keys(conditions).length === 0) {
        throw new Error("Please enter at least one rule condition.");
    }

    if (
        conditions.overs_remaining_min !== undefined &&
        conditions.overs_remaining_max !== undefined &&
        conditions.overs_remaining_min > conditions.overs_remaining_max
    ) {
        throw new Error("Minimum overs cannot exceed maximum overs.");
    }

    if (
        conditions.required_run_rate_min !== undefined &&
        conditions.required_run_rate_max !== undefined &&
        conditions.required_run_rate_min > conditions.required_run_rate_max
    ) {
        throw new Error("Minimum run rate cannot exceed maximum run rate.");
    }

    if (
        conditions.wickets_remaining_min !== undefined &&
        conditions.wickets_remaining_max !== undefined &&
        conditions.wickets_remaining_min > conditions.wickets_remaining_max
    ) {
        throw new Error("Minimum wickets cannot exceed maximum wickets.");
    }

    return {
        description: description,
        recommendation: recommendation,
        explanation: explanation,
        conditions: conditions
    };

}


// Add or update a rule
ruleForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    try {

        const ruleData = collectRuleData();

        const url = editingRuleId
            ? "/api/rules/" + editingRuleId
            : "/api/rules";

        const method = editingRuleId ? "PUT" : "POST";

        const response = await fetch(url, {

            method: method,

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(ruleData)

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to save rule.");
        }

        ruleMessage.textContent = editingRuleId
            ? "Rule updated successfully!"
            : "New rule added successfully!";

        ruleForm.reset();

        editingRuleId = null;

        formHeading.textContent = "Add New Rule";

        saveRuleButton.textContent = "Add Rule";

        cancelEditButton.style.display = "none";

        await loadRules();

    } catch (error) {

        ruleMessage.textContent = "Error: " + error.message;

    }

});


// Fill the form with an existing rule
function editRule(rule) {

    editingRuleId = rule.id;

    document.getElementById("description").value = rule.description;

    document.getElementById("recommendation").value =
        rule.recommendation;

    document.getElementById("explanation").value =
        rule.explanation;

    conditionFields.forEach(function(field) {

        document.getElementById(field).value =
            rule.conditions[field] ?? "";

    });

    formHeading.textContent = "Edit Rule: " + rule.id;

    saveRuleButton.textContent = "Update Rule";

    cancelEditButton.style.display = "inline-block";

    ruleMessage.textContent = "";

    ruleForm.scrollIntoView({ behavior: "smooth" });

}


// Delete an existing rule
async function removeRule(ruleId) {

    if (!confirm("Are you sure you want to delete " + ruleId + "?")) {
        return;
    }

    try {

        const response = await fetch("/api/rules/" + ruleId, {

            method: "DELETE"

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to delete rule.");
        }

        ruleMessage.textContent = "Rule deleted successfully!";

        await loadRules();

    } catch (error) {

        ruleMessage.textContent = "Error: " + error.message;

    }

}


// Cancel editing
cancelEditButton.addEventListener("click", function() {

    ruleForm.reset();

    editingRuleId = null;

    formHeading.textContent = "Add New Rule";

    saveRuleButton.textContent = "Add Rule";

    cancelEditButton.style.display = "none";

    ruleMessage.textContent = "";

});


// Load rules when page opens
loadRules();
