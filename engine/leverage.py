import pandas as pd
from engine.ownership import calculate_ownership
from engine.scoring import score_team

def calculate_event_leverage(event, my_team, teams, rules):
    """Compare your score impact for this event with average opponent impact."""
    rows = []
    player = event["player"]
    ownership = calculate_ownership(teams).get(player, {})
    own_before = score_team(my_team, [], rules)
    own_after = score_team(my_team, [event], rules)
    my_delta = own_after - own_before

    opponent_deltas = []
    for team in teams:
        if team["team_id"] == "YOU":
            continue
        delta = score_team(team, [event], rules)
        opponent_deltas.append(delta)
    avg_opp = sum(opponent_deltas) / len(opponent_deltas) if opponent_deltas else 0
    leverage = my_delta - avg_opp

    rows.append({
        "player": player,
        "ownership_pct": ownership.get("ownership_pct", 0),
        "captain_pct": ownership.get("captain_pct", 0),
        "vice_captain_pct": ownership.get("vice_captain_pct", 0),
        "your_points": my_delta,
        "avg_opponent_points": avg_opp,
        "leverage": leverage,
    })
    return pd.DataFrame(rows).sort_values("leverage", ascending=False)

def classify_rooting(leverage):
    if leverage > 0.01:
        return ("🟢 ROOT FOR", "This event benefits you more than the average opponent.")
    if leverage < -0.01:
        return ("🔴 ROOT AGAINST", "This event benefits your opponents more than you.")
    return ("⚪ LOW DIFFERENTIAL", "This event has similar impact on you and opponents.")
