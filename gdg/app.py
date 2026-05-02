import sys
import os
from flask import Flask, render_template_string

# Add the parent directory to sys.path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import PLAYERS_DATA_PATH, EVENTS_DATA_PATH
from agents.event_agent import EventAgent
from agents.context_agent import ContextAgent
from agents.commentary_agent import CommentaryAgent
from utils.formatter import format_commentary

app = Flask(__name__)

@app.route('/')
def home():
    # 1. Initialize Agents
    event_agent = EventAgent(EVENTS_DATA_PATH)
    context_agent = ContextAgent(PLAYERS_DATA_PATH)
    commentary_agent = CommentaryAgent()

    # 2. Load events
    events = event_agent.get_events()
    
    if not events:
        return "No events to process."

    commentaries = []
    
    # Process each event sequentially
    for event in events:
        # 3. Enrich using Context Agent
        enriched_event = context_agent.enrich_event(event)
        
        # 4. Generate commentary using Commentary Agent
        commentary_text = commentary_agent.generate(enriched_event)
        
        # 5. Format output
        formatted_output = format_commentary(event, commentary_text)
        commentaries.append(formatted_output)

    # Simple HTML template to display the commentary
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>IPL Commentary Box</title>
        <style>
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                background-color: #f0f2f5; 
                margin: 0; 
                padding: 40px; 
            }
            .container { 
                max-width: 650px; 
                margin: 0 auto; 
                background: white; 
                padding: 30px; 
                border-radius: 12px; 
                box-shadow: 0 8px 16px rgba(0,0,0,0.1); 
            }
            h1 { 
                color: #1a1a1a; 
                text-align: center; 
                border-bottom: 2px solid #e4e6eb; 
                padding-bottom: 15px; 
                margin-bottom: 25px;
            }
            .commentary-item { 
                padding: 15px; 
                margin-bottom: 15px;
                border-left: 4px solid #0056b3;
                background-color: #f8f9fa;
                border-radius: 0 8px 8px 0;
            }
            .header { 
                font-weight: bold; 
                color: #0056b3; 
                font-size: 1.1em;
            }
            .text { 
                margin-top: 8px; 
                font-style: italic; 
                color: #444; 
                font-size: 1.05em;
                line-height: 1.4;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🏏 Simulated IPL Commentary Box 🎙️</h1>
            {% for c in commentaries %}
                <div class="commentary-item">
                    {% set parts = c.split('\\n') %}
                    <div class="header">{{ parts[0] }}</div>
                    <div class="text">{{ parts[1] }}</div>
                </div>
            {% endfor %}
        </div>
    </body>
    </html>
    """
    
    return render_template_string(html_template, commentaries=commentaries)

if __name__ == '__main__':
    # Run the app locally on port 5000
    app.run(host='127.0.0.1', port=5000, debug=True)
