
# CricketGenius - Live Match Service
# Demonstration data until a live cricket API is connected.


def get_live_matches():

    matches = [

        {
            "id": 1,
            "team1": "Pakistan",
            "team2": "India",
            "score1": "165/5",
            "score2": "120/3",
            "overs": "15.2",
            "status": "Demo: Pakistan vs India",
            "match_type": "T20"
        },

        {
            "id": 2,
            "team1": "Australia",
            "team2": "England",
            "score1": "210/6",
            "score2": "0/0",
            "overs": "0.0",
            "status": "Demo: Australia vs England",
            "match_type": "ODI"
        }

    ]

    return matches
