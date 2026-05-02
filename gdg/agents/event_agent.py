import json

class EventAgent:
    """
    Reads match events from JSON.
    Each event contains over, batsman, bowler, and event type.
    """
    def __init__(self, data_path):
        self.data_path = data_path
        self.events = self._load_events()

    def _load_events(self):
        try:
            with open(self.data_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"Error: Could not find {self.data_path}")
            return []
            
    def get_events(self):
        """Returns the list of match events."""
        return self.events
