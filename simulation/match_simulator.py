class MatchSimulator:
    def __init__(self, events):
        self.events = events
        self.index = 0

    def next_event(self):
        if self.index >= len(self.events):
            return None
        event = self.events[self.index]
        self.index += 1
        return event

    def reset(self):
        self.index = 0
