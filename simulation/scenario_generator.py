def generate_scenario(player, event_type="runs", runs=4):
    return {
        "event_id": f"scenario-{player}",
        "over": 0, "ball": 1, "player": player,
        "batter": player, "bowler": "Demo Bowler",
        "event_type": event_type, "runs": runs,
        "boundary": runs == 4, "six": runs == 6,
        "description": f"Scenario: {player} event ({event_type})."
    }
