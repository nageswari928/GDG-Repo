def format_commentary(event_data, commentary_text):
    """
    Formats commentary output nicely
    Example:
      15.3 | Kohli vs Rashid -> FOUR
      "Brilliant cover drive!"
    """
    header = f"{event_data['over']} | {event_data['batsman'].split()[-1] if ' ' in event_data['batsman'] else event_data['batsman']} vs {event_data['bowler'].split()[-1] if ' ' in event_data['bowler'] else event_data['bowler']} -> {event_data['event']}"
    commentary = f"\"{commentary_text}\""
    return f"{header}\n{commentary}\n"
