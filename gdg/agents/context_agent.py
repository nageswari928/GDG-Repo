import csv

class ContextAgent:
    """
    Loads player info from players.csv
    Adds context like batting style and bowler type.
    """
    def __init__(self, players_data_path):
        self.players_data_path = players_data_path
        self.player_profiles = self._load_players()

    def _load_players(self):
        profiles = {}
        try:
            with open(self.players_data_path, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    profiles[row['player']] = row['style']
        except FileNotFoundError:
            print(f"Error: Could not find {self.players_data_path}")
        return profiles

    def enrich_event(self, event):
        """
        Takes an event dictionary and adds player context.
        """
        enriched = event.copy()
        
        # Add context for batsman and bowler if available
        batsman_name = enriched.get("batsman")
        bowler_name = enriched.get("bowler")
        
        enriched["batsman_style"] = self.player_profiles.get(batsman_name, "unknown")
        enriched["bowler_style"] = self.player_profiles.get(bowler_name, "unknown")
        
        return enriched
