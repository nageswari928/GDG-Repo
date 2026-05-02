import os

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data paths
PLAYERS_DATA_PATH = os.path.join(BASE_DIR, "data", "players.csv")
EVENTS_DATA_PATH = os.path.join(BASE_DIR, "data", "sample_events.json")
