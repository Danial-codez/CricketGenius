
# CricketGenius - Cricket Rules Expert

CRICKET_RULES = {

    "lbw": {
        "name": "Leg Before Wicket (LBW)",
        "description": (
            "A batter may be given out LBW if the ball hits "
            "the batter's person instead of the bat and the "
            "conditions of the LBW law are satisfied."
        ),
        "explanation": (
            "The umpire considers where the ball pitched, "
            "where it struck the batter, whether it hit the bat "
            "first, and whether it would have hit the wickets."
        )
    },

    "no_ball": {
        "name": "No Ball",
        "description": (
            "A no-ball is an illegal delivery under the "
            "applicable cricket playing conditions."
        ),
        "explanation": (
            "Examples include certain front-foot oversteps "
            "and dangerous or illegal deliveries."
        )
    },

    "wide": {
        "name": "Wide Ball",
        "description": (
            "A wide is called when a delivery is too wide or "
            "high for the batter to play a normal cricket shot, "
            "subject to the applicable playing conditions."
        ),
        "explanation": (
            "The umpire judges the delivery in relation to "
            "the batter's position and ability to play a shot."
        )
    },

    "run_out": {
        "name": "Run Out",
        "description": (
            "A batter can be run out when they are out of "
            "their ground and their wicket is fairly put down "
            "by the fielding side while the ball is in play."
        ),
        "explanation": (
            "The batter must be outside their ground when "
            "the wicket is put down, subject to the law."
        )
    },

    "bowled": {
        "name": "Bowled",
        "description": (
            "A batter is out Bowled if a fair delivery "
            "puts down their wicket, even if it first touches "
            "the batter's bat or person."
        ),
        "explanation": (
            "The delivery must result in the wicket being "
            "put down under the conditions of the law."
        )
    }

}


def get_cricket_rule(topic):

    topic = topic.lower().strip()

    if topic in CRICKET_RULES:
        return CRICKET_RULES[topic]

    return {
        "name": "Rule Not Found",
        "description": "This cricket rule is not available in the knowledge base.",
        "explanation": "Try searching for LBW, no_ball, wide, run_out or bowled."
    }
