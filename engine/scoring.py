def score_team(team, events, rules):
    """Calculate a team's fantasy points from the supplied event list."""
    selected = set(team["players"])
    total = 0.0
    for event in events:
        if event["player"] not in selected:
            continue
        base = 0
        if event["event_type"] == "runs":
            base = event.get("runs", 0) * rules["run"]
            if event.get("boundary"):
                base += rules["boundary_bonus"]
            if event.get("six"):
                base += rules["six_bonus"]
        elif event["event_type"] == "wicket":
            base = rules["wicket"]
            if event.get("bowled_or_lbw"):
                base += rules["bowled_lbw_bonus"]
        if event["player"] == team.get("captain"):
            base *= rules["captain_multiplier"]
        elif event["player"] == team.get("vice_captain"):
            base *= rules["vice_captain_multiplier"]
        total += base
    return round(total, 2)
