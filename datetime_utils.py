# datetime_utils.py
from datetime import datetime


def get_current_date():
    """Returns today's date in a readable format."""
    today = datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."


def get_current_time():
    """Returns the current time in a 12-hour format."""
    now = datetime.now().strftime("%I:%M %p")
    return f"It's currently {now}."