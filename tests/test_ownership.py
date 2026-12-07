from engine.ownership import calculate_ownership

def test_ownership_excludes_user():
    teams = [
        {"team_id":"YOU","players":["A"],"captain":"A","vice_captain":"B"},
        {"team_id":"T1","players":["A","B"],"captain":"A","vice_captain":"B"},
        {"team_id":"T2","players":["B"],"captain":"B","vice_captain":"A"},
    ]
    data = calculate_ownership(teams)
    assert data["A"]["ownership_pct"] == 50
