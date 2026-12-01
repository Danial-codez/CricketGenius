# CricketGenius – Cricket Expert System

## Project Overview

CricketGenius is a web-based, rule-based cricket expert system developed using Python and Flask. It provides cricket match recommendations, player performance analysis, cricket rules information, and match history.

The system uses a knowledge base of IF–THEN rules and a forward-chaining inference engine to generate recommendations from match information.

## Main Features

1. **Match Strategy Expert:** Analyzes overs remaining, required run rate, and wickets remaining to suggest match strategies.
2. **Player Performance Expert:** Calculates batting strike rate, batting average, and bowling economy, then provides performance insights.
3. **Cricket Rules Expert:** Provides explanations of cricket rules such as LBW, No Ball, Wide Ball, Run Out, and Bowled.
4. **Live Matches:** Displays sample match information. The current version uses demonstration data, not a real-time cricket API.
5. **Knowledge Base Editor:** Allows users to add, edit, and delete match strategy rules.
6. **Match History:** Stores previous match strategy analyses using SQLite.
7. **Explanation Facility:** Displays the rules that fired and explains why each recommendation was generated.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- JSON

## Project Structure

```text
CricketGenius/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── dashboard.html
│   ├── player_analysis.html
│   ├── cricket_rules.html
│   ├── history.html
│   ├── knowledge_base.html
│   └── live_matches.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── script.js
│       ├── player.js
│       ├── rules.js
│       ├── history.js
│       ├── knowledge_base.js
│       └── live_matches.js
│
├── expert_system/
│   ├── inference_engine.py
│   ├── knowledge_base.py
│   ├── player_expert.py
│   ├── cricket_rules.py
│   └── match_rules.json
│
├── database/
│   └── database.py
│
└── services/
    └── live_cricket.py
```

The SQLite database file is created automatically when the application initializes.

## Expert System Working

### Knowledge Base

The knowledge base stores cricket match strategy rules in a JSON file. Each rule contains:

- Rule ID
- Description
- Conditions
- Recommendation
- Explanation

### Forward Chaining

The inference engine uses forward chaining:

1. The user enters match information.
2. The system treats the entered values as facts.
3. The inference engine checks these facts against the conditions in the knowledge base.
4. When a rule's conditions are satisfied, that rule fires.
5. The system displays the recommendation and its explanation.

### Example

**Facts:**
- Overs remaining: 4
- Required run rate: 12
- Wickets remaining: 2

**Possible conclusions:**
- Play aggressively in the remaining overs.
- Protect the remaining wickets.

The system displays the applicable rule IDs and explanations.

## Installation and Execution

### Requirements

- Python 3 installed
- Visual Studio Code or another Python editor
- Web browser

### Steps

1. Download or clone the project.
2. Open the project folder in the terminal.
3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Database

CricketGenius uses SQLite to store match analysis history. The database is initialized automatically when the Flask application starts.

## Current Limitations

- Live Matches currently displays sample demonstration data rather than real-time scores.
- The inference engine performs a one-pass forward-chaining evaluation of the available rules.
- Player performance analysis uses simplified statistical calculations.

## Future Improvements

- Integrate a real-time cricket data API.
- Add more cricket strategy rules.
- Improve player statistics and analysis.
- Add user authentication.
- Expand match history and reporting features.

## Conclusion

CricketGenius demonstrates how a rule-based expert system can apply domain knowledge to cricket-related problems. It combines a knowledge base, inference engine, explanation facility, and web interface to provide understandable cricket recommendations.