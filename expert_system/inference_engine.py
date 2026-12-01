
# CricketGenius - Inference Engine

from expert_system.knowledge_base import get_match_rules


def check_condition(facts, conditions):

    for condition, value in conditions.items():

        if condition.endswith("_max"):

            fact_name = condition.replace("_max", "")

            if facts.get(fact_name) is None:
                return False

            if facts[fact_name] > value:
                return False

        elif condition.endswith("_min"):

            fact_name = condition.replace("_min", "")

            if facts.get(fact_name) is None:
                return False

            if facts[fact_name] < value:
                return False

    return True


def run_inference(facts):

    results = []

    for rule in get_match_rules():

        if check_condition(facts, rule["conditions"]):

            results.append({
                "rule_id": rule["id"],
                "recommendation": rule["recommendation"],
                "explanation": rule["explanation"]
            })

    return results
