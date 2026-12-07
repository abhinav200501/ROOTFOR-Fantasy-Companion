import pandas as pd
from engine.scoring import score_team

def rank_teams(teams, events, rules):
    rows = []
    for team in teams:
        rows.append({
            "team_id": team["team_id"],
            "team_name": team["team_name"],
            "points": score_team(team, events, rules),
        })
    df = pd.DataFrame(rows).sort_values(["points", "team_id"], ascending=[False, True])
    df["rank"] = range(1, len(df) + 1)
    return df[["rank", "team_name", "points", "team_id"]].reset_index(drop=True)
