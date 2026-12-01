
from flask import Flask, render_template, request, jsonify
from expert_system.player_expert import analyze_player_performance
from expert_system.cricket_rules import get_cricket_rule
from expert_system.knowledge_base import (
    get_match_rules,
    add_rule,
    update_rule,
    delete_rule
)
from services.live_cricket import get_live_matches

from expert_system.inference_engine import run_inference
from database.database import (
    initialize_database,
    save_match,
    get_match_history
)

app = Flask(__name__)


# Initialize database
initialize_database()


# Dashboard
@app.route("/")
def home():
    return render_template("dashboard.html")

# Player Analysis Page
@app.route("/player-analysis")
def player_analysis_page():
    return render_template("player_analysis.html")

# Manual match analysis
@app.route("/analyze", methods=["POST"])
def analyze_match():

    data = request.get_json()

    try:
        facts = {
            "overs_remaining": float(data["overs_remaining"]),
            "required_run_rate": float(data["required_run_rate"]),
            "wickets_remaining": int(data["wickets_remaining"])
        }

        # Run the expert system
        results = run_inference(facts)

        # Save analysis in database
        save_match("Manual", facts, results)

        return jsonify({
            "success": True,
            "facts": facts,
            "recommendations": results
        })

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "success": False,
            "error": "Please provide valid match information."
        }), 400


# Player Performance Analysis
@app.route("/analyze-player", methods=["POST"])
def analyze_player():

    data = request.get_json()

    try:
        stats = {
            "runs": int(data["runs"]),
            "balls_faced": int(data["balls_faced"]),
            "dismissals": int(data["dismissals"]),
            "wickets": int(data["wickets"]),
            "overs_bowled": float(data["overs_bowled"]),
            "runs_conceded": int(data["runs_conceded"])
        }

        # Run Player Performance Expert
        results = analyze_player_performance(stats)

        return jsonify({
            "success": True,
            "metrics": results["metrics"],
            "insights": results["insights"]
        })

    except (KeyError, TypeError, ValueError):

        return jsonify({
            "success": False,
            "error": "Please provide valid player statistics."
        }), 400
# Cricket Rules Page
@app.route("/cricket-rules")
def cricket_rules_page():
    return render_template("cricket_rules.html")

# Cricket Rules Expert
@app.route("/cricket-rule", methods=["POST"])
def cricket_rule():

    data = request.get_json()

    try:
        topic = data["topic"]

        result = get_cricket_rule(topic)

        return jsonify({
            "success": True,
            "rule": result
        })

    except (KeyError, TypeError):

        return jsonify({
            "success": False,
            "error": "Please provide a valid cricket rule topic."
        }), 400

# Knowledge Base Editor Page
@app.route("/knowledge-base")
def knowledge_base_page():
    return render_template("knowledge_base.html")
# Knowledge Base API

# Get all knowledge base rules
@app.route("/api/rules", methods=["GET"])
def get_rules():

    rules = get_match_rules()

    return jsonify(rules)


# Add a new rule
@app.route("/api/rules", methods=["POST"])
def create_rule():

    data = request.get_json()

    try:

        rule = {
            "description": data["description"],
            "conditions": data["conditions"],
            "recommendation": data["recommendation"],
            "explanation": data["explanation"]
        }

        new_rule = add_rule(rule)

        return jsonify({
            "success": True,
            "rule": new_rule
        }), 201

    except (KeyError, TypeError, ValueError):

        return jsonify({
            "success": False,
            "error": "Please provide all required rule information."
        }), 400


# Update an existing rule
@app.route("/api/rules/<rule_id>", methods=["PUT"])
def edit_rule(rule_id):

    data = request.get_json()

    try:

        updated_rule = {
            "description": data["description"],
            "conditions": data["conditions"],
            "recommendation": data["recommendation"],
            "explanation": data["explanation"]
        }

        result = update_rule(rule_id, updated_rule)

        if result is None:

            return jsonify({
                "success": False,
                "error": "Rule not found."
            }), 404

        return jsonify({
            "success": True,
            "rule": result
        })

    except (KeyError, TypeError, ValueError):

        return jsonify({
            "success": False,
            "error": "Please provide valid rule information."
        }), 400


# Delete an existing rule
@app.route("/api/rules/<rule_id>", methods=["DELETE"])
def remove_rule(rule_id):

    deleted = delete_rule(rule_id)

    if not deleted:

        return jsonify({
            "success": False,
            "error": "Rule not found."
        }), 404

    return jsonify({
        "success": True,
        "message": "Rule deleted successfully."
    })


# Match History Page
@app.route("/history")
def match_history_page():
    return render_template("history.html")


# Match History Data API
@app.route("/api/history")
def match_history_data():

    history = get_match_history()

    return jsonify(history)


@app.route("/live-matches")
def live_matches_page():
    return render_template("live_matches.html")


@app.route("/api/live-matches")
def live_matches_data():
    return jsonify({
        "demo": True,
        "matches": get_live_matches()
    })

if __name__ == "__main__":
    app.run(debug=True)
