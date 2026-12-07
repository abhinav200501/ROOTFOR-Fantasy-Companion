from engine.rank_calculator import rank_teams

def test_rank_order():
    rules = {"run":1,"boundary_bonus":0,"six_bonus":0,"wicket":0,
             "bowled_lbw_bonus":0,"captain_multiplier":1,"vice_captain_multiplier":1}
    teams = [
        {"team_id":"YOU","team_name":"You","players":["A"],"captain":"A","vice_captain":"B"},
        {"team_id":"T1","team_name":"Other","players":["B"],"captain":"B","vice_captain":"A"},
    ]
    event = {"player":"A","event_type":"runs","runs":3}
    result = rank_teams(teams, [event], rules)
    assert result.iloc[0]["team_id"] == "YOU"
