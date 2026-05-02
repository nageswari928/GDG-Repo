# Simulated Real-Time Cricket Commentary Generator

A Python-based agentic AI project that generates natural language cricket commentary based on structured match events. This simulates a real-time IPL commentary feed using simple rule-based generation and templates.

## 🧠 Agent Architecture

The system is designed as a multi-agent pipeline:

1. **Event Agent (`agents/event_agent.py`)**: Responsible for reading structured match events (e.g., from JSON) and yielding them into the pipeline.
2. **Context Agent (`agents/context_agent.py`)**: Enriches the basic event data by loading player profiles (from CSV) and attaching metadata like batting style and bowler type.
3. **Commentary Agent (`agents/commentary_agent.py`)**: Consumes the enriched event data and uses randomized string templates to generate realistic, varied commentary.

## 📁 File Structure

- `main.py`: Entry point that glues the agents together.
- `agents/`: Contains the logic for the different agents.
- `data/`: Contains mock data (`players.csv`, `sample_events.json`).
- `utils/`: Contains formatting logic and commentary templates.
- `config/`: Contains global settings like data paths.

## 🚀 How to Run

1. Ensure you have Python installed. No external dependencies are required.
2. Navigate to the `gdg` folder.
3. Run the main script:
   ```bash
   python main.py
   ```

## 🎯 Sample Output

```
15.3 | Kohli vs Rashid -> FOUR
"That’s beautifully played by Virat Kohli! Cracks it through covers for four!"

18.2 | Dhoni vs Bumrah -> SIX
"MS Dhoni finishes in style! Launches it into the stands!"
```
