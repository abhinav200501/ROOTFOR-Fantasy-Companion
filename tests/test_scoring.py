from engine.scoring import score_team

def test_runs_and_captain_multiplier():
    team = {"players":["A"], "captain":"A", "vice_captain":"B"}
    rules = {"run":1,"boundary_bonus":1,"six_bonus":2,"wicket":30,
             "bowled_lbw_bonus":8,"captain_multiplier":2,"vice_captain_multiplier":1.5}
    event = {"player":"A","event_type":"runs","runs":4,"boundary":True,"six":False}
    assert score_team(team, [event], rules) == 10
