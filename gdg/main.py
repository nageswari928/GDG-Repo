import sys
import os

# Add the parent directory to sys.path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import PLAYERS_DATA_PATH, EVENTS_DATA_PATH
from agents.event_agent import EventAgent
from agents.context_agent import ContextAgent
from agents.commentary_agent import CommentaryAgent
from utils.formatter import format_commentary

def main():
    # 1. Initialize Agents
    event_agent = EventAgent(EVENTS_DATA_PATH)
    context_agent = ContextAgent(PLAYERS_DATA_PATH)
    commentary_agent = CommentaryAgent()

    # 2. Load events
    events = event_agent.get_events()
    
    if not events:
        print("No events to process.")
        return

    print("Welcome to the Simulated IPL Commentary Box!\n")

    # Process each event sequentially
    for event in events:
        # 3. Enrich using Context Agent
        enriched_event = context_agent.enrich_event(event)
        
        # 4. Generate commentary using Commentary Agent
        commentary_text = commentary_agent.generate(enriched_event)
        
        # 5. Format and print output sequentially
        formatted_output = format_commentary(event, commentary_text)
        print(formatted_output)

if __name__ == "__main__":
    main()
