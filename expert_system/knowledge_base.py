
# CricketGenius - Knowledge Base Management

import json
from pathlib import Path


# Location of the knowledge base file
KB_FILE = Path(__file__).resolve().parent / "match_rules.json"


# Default rules
DEFAULT_MATCH_RULES = [

    {
        "id": "R1",
        "description": "High required run rate with few overs remaining",
        "conditions": {
            "overs_remaining_max": 5,
            "required_run_rate_min": 10
        },
        "recommendation": "Play aggressively in the remaining overs.",
        "explanation": "The required run rate is high and only a few overs remain."
    },

    {
        "id": "R2",
        "description": "Very few wickets remaining",
        "conditions": {
            "wickets_remaining_max": 3
        },
        "recommendation": "Protect the remaining wickets.",
        "explanation": "Few wickets remain, so avoid unnecessary risky shots."
    },

    {
        "id": "R3",
        "description": "Manageable required run rate",
        "conditions": {
            "required_run_rate_max": 6,
            "overs_remaining_min": 10
        },
        "recommendation": "Build the innings steadily.",
        "explanation": "The required run rate is manageable and sufficient overs remain."
    },

    {
        "id": "R4",
        "description": "Many wickets available near the end",
        "conditions": {
            "wickets_remaining_min": 7,
            "overs_remaining_max": 10
        },
        "recommendation": "Consider increasing the scoring rate.",
        "explanation": "Several wickets are available and the innings is approaching its final overs."
    }

]


# Load rules from JSON file
def load_rules():

    if not KB_FILE.exists():
        save_rules(DEFAULT_MATCH_RULES)

    with open(KB_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save rules to JSON file
def save_rules(rules):

    with open(KB_FILE, "w", encoding="utf-8") as file:
        json.dump(rules, file, indent=4)


# Get all rules
def get_match_rules():

    return load_rules()


# Add a new rule
def add_rule(rule):

    rules = load_rules()

    existing_ids = [
        int(item["id"][1:])
        for item in rules
        if item["id"].startswith("R") and item["id"][1:].isdigit()
    ]

    next_id = max(existing_ids, default=0) + 1

    rule["id"] = "R" + str(next_id)

    rules.append(rule)

    save_rules(rules)

    return rule


# Update an existing rule
def update_rule(rule_id, updated_rule):

    rules = load_rules()

    for index, rule in enumerate(rules):

        if rule["id"] == rule_id:

            updated_rule["id"] = rule_id

            rules[index] = updated_rule

            save_rules(rules)

            return updated_rule

    return None


# Delete a rule
def delete_rule(rule_id):

    rules = load_rules()

    updated_rules = [
        rule for rule in rules
        if rule["id"] != rule_id
    ]

    if len(updated_rules) == len(rules):
        return False

    save_rules(updated_rules)

    return True
