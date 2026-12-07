def apply_correction(events, event_id, replacement=None, void=False):
    """Return a new event list with a reviewed event replaced or removed."""
    updated = []
    found = False
    for event in events:
        if event.get("event_id") == event_id:
            found = True
            if replacement is not None and not void:
                updated.append(replacement)
        else:
            updated.append(event)
    if not found:
        raise KeyError(f"Unknown event_id: {event_id}")
    return updated
