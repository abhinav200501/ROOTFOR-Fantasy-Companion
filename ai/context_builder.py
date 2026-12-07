def build_event_context(event, impacts, rank, points):
    impact_records = impacts.to_dict(orient="records") if hasattr(impacts, "to_dict") else impacts
    return {
        "current_event": event,
        "impact_calculation": impact_records,
        "your_current_rank": rank,
        "your_current_points": points,
        "data_mode": "simulated demonstration",
    }
