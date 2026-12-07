def normalize_event(raw):
    required = ["over", "ball", "player", "event_type", "description"]
    missing = [key for key in required if key not in raw]
    if missing:
        raise ValueError(f"Event missing required fields: {missing}")
    return dict(raw)
