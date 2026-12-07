from data.sample_data import build_demo

def create_simulated_contest(seed=7):
    teams, my_team, events, rules = build_demo(seed)
    return teams, my_team
