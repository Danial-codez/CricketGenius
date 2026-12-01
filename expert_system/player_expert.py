
# CricketGenius - Player Performance Expert


def analyze_player_performance(stats):

    insights = []

    # Extract batting statistics
    runs = stats.get("runs", 0)
    balls_faced = stats.get("balls_faced", 0)
    dismissals = stats.get("dismissals", 0)

    # Extract bowling statistics
    wickets = stats.get("wickets", 0)
    overs_bowled = stats.get("overs_bowled", 0)
    runs_conceded = stats.get("runs_conceded", 0)

    # Calculate batting strike rate
    if balls_faced > 0:
        strike_rate = (runs / balls_faced) * 100
    else:
        strike_rate = 0

    # Calculate batting average
    if dismissals > 0:
        batting_average = runs / dismissals
    else:
        batting_average = 0

    # Calculate bowling economy
    if overs_bowled > 0:
        economy = runs_conceded / overs_bowled
    else:
        economy = 0

    # Batting analysis
    if strike_rate >= 140:
        insights.append({
            "category": "Batting",
            "result": "Excellent scoring rate",
            "explanation": "The player is scoring runs quickly."
        })

    elif balls_faced >= 10 and strike_rate < 80:
        insights.append({
            "category": "Batting",
            "result": "Low scoring rate",
            "explanation": "The player is scoring relatively slowly."
        })

    if batting_average >= 40:
        insights.append({
            "category": "Batting",
            "result": "Strong batting consistency",
            "explanation": "The player's batting average is 40 or higher."
        })

    elif dismissals >= 5 and batting_average < 20:
        insights.append({
            "category": "Batting",
            "result": "Batting improvement needed",
            "explanation": "The player's batting average is below 20."
        })

    # Bowling analysis
    if wickets >= 3:
        insights.append({
            "category": "Bowling",
            "result": "Effective wicket-taking",
            "explanation": "The player has taken at least three wickets."
        })

    if economy <= 6 and overs_bowled > 0:
        insights.append({
            "category": "Bowling",
            "result": "Economical bowling",
            "explanation": "The bowling economy rate is 6 or below."
        })

    elif economy >= 10 and overs_bowled > 0:
        insights.append({
            "category": "Bowling",
            "result": "Expensive bowling",
            "explanation": "The bowling economy rate is 10 or above."
        })

    return {
        "metrics": {
            "strike_rate": round(strike_rate, 2),
            "batting_average": round(batting_average, 2),
            "economy": round(economy, 2)
        },
        "insights": insights
    }
