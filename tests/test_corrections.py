from engine.correction_handler import apply_correction

def test_void_event():
    events = [{"event_id":"x","runs":4},{"event_id":"y","runs":2}]
    assert apply_correction(events, "x", void=True) == [events[1]]
