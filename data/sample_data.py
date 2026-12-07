import random

PLAYERS = ["Kohli", "Maxwell", "Bumrah", "Head", "Jadeja", "Rohit",
           "Surya", "Hardik", "Shami", "Gill", "Pant", "Siraj", "Warner"]

def build_demo(seed=7):
    random.seed(seed)
    my_team = {
        "team_id": "YOU", "team_name": "Your XI",
        "players": ["Kohli", "Maxwell", "Head", "Jadeja", "Rohit",
                    "Surya", "Hardik", "Shami", "Gill", "Pant", "Siraj"],
        "captain": "Head", "vice_captain": "Maxwell"
    }
    teams = [my_team]
    for i in range(1, 100):
        players = random.sample(PLAYERS, 11)
        captain = random.choice(players)
        vice = random.choice([p for p in players if p != captain])
        teams.append({
            "team_id": f"T{i:03d}", "team_name": f"Contestant {i}",
            "players": players, "captain": captain, "vice_captain": vice
        })

    events = [
        {"event_id":"e1","over":1,"ball":1,"player":"Kohli","batter":"Kohli","bowler":"Starc",
         "event_type":"runs","runs":4,"boundary":True,"six":False,"description":"Kohli hits a four."},
        {"event_id":"e2","over":1,"ball":2,"player":"Maxwell","batter":"Maxwell","bowler":"Starc",
         "event_type":"runs","runs":6,"boundary":False,"six":True,"description":"Maxwell launches a six."},
        {"event_id":"e3","over":1,"ball":3,"player":"Bumrah","batter":"Head","bowler":"Bumrah",
         "event_type":"wicket","runs":0,"boundary":False,"six":False,"bowled_or_lbw":True,
         "description":"Bumrah bowls Head."},
        {"event_id":"e4","over":1,"ball":4,"player":"Head","batter":"Head","bowler":"Bumrah",
         "event_type":"runs","runs":1,"boundary":False,"six":False,"description":"Head takes a single."},
        {"event_id":"e5","over":1,"ball":5,"player":"Jadeja","batter":"Jadeja","bowler":"Starc",
         "event_type":"runs","runs":2,"boundary":False,"six":False,"description":"Jadeja runs two."},
    ]
    rules = {
        "run": 1, "boundary_bonus": 1, "six_bonus": 2,
        "wicket": 30, "bowled_lbw_bonus": 8,
        "captain_multiplier": 2.0, "vice_captain_multiplier": 1.5
    }
    return teams, my_team, events, rules
