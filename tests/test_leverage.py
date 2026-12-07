from engine.leverage import classify_rooting

def test_rooting_labels():
    assert classify_rooting(5)[0] == "🟢 ROOT FOR"
    assert classify_rooting(-5)[0] == "🔴 ROOT AGAINST"
    assert classify_rooting(0)[0] == "⚪ LOW DIFFERENTIAL"
