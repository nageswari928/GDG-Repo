import random
from utils.templates import COMMENTARY_TEMPLATES

class CommentaryAgent:
    """
    Generates commentary using event data and player context.
    Uses templates and random variation.
    """
    def generate(self, enriched_event):
        event_type = enriched_event.get("event")
        batsman = enriched_event.get("batsman")
        bowler = enriched_event.get("bowler")
        batsman_style = enriched_event.get("batsman_style")
        
        # Fallback if no templates exist for this event type
        if event_type not in COMMENTARY_TEMPLATES:
            return f"Action on the field: {batsman} facing {bowler}."
            
        templates = COMMENTARY_TEMPLATES[event_type]
        chosen_template = random.choice(templates)
        
        # Format the chosen template with the event context
        commentary = chosen_template.format(
            batsman=batsman,
            bowler=bowler,
            batsman_style=batsman_style
        )
        
        return commentary
