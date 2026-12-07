from collections import Counter

def calculate_ownership(teams):
    """Return player ownership counts and percentages across opponent teams."""
    opponents = [t for t in teams if t["team_id"] != "YOU"]
    n = max(len(opponents), 1)
    counts = Counter(p for team in opponents for p in set(team["players"]))
    captain_counts = Counter(t["captain"] for t in opponents)
    vice_counts = Counter(t["vice_captain"] for t in opponents)
    return {
        player: {
            "picked": counts[player],
            "ownership_pct": 100 * counts[player] / n,
            "captain_pct": 100 * captain_counts[player] / n,
            "vice_captain_pct": 100 * vice_counts[player] / n,
        }
        for player in counts
    }
