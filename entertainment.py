# entertainment.py
import random

INTERACTIVE_JOKES = [
    (
        "Why did the engineering student bring a ladder to class?",
        "Because they heard the course was on another level!",
    ),
    (
        "Why do programmers prefer dark mode?",
        "Because light attracts bugs!",
    ),
    (
        "Why did the Python programmer wear glasses?",
        "Because they couldn't C!",
    ),
    (
        "Why was the computer cold at the college lab?",
        "Because it left its Windows open!",
    ),
    (
        "Why did the developer miss the exam?",
        "Because they got stuck in a while loop!",
    ),
    (
        "Why do college students love coffee so much?",
        "Because 'sleep' is a luxury that isn't in the syllabus!",
    ),
]

QUOTES = [
    "Small steps every day add up to big results.",
    "Progress, not perfection, is what moves you forward.",
    "You don't have to see the whole staircase—just take the first step.",
]

FACTS = [
    "Python was named after the comedy group Monty Python, not the snake.",
    "Honey never spoils—archaeologists have found 3,000-year-old honey that is still edible.",
    "Octopuses have three hearts and blue blood.",
]


def get_joke_pair():
    """Returns a (setup, punchline) tuple for an interactive joke."""
    return random.choice(INTERACTIVE_JOKES)


def get_quote():
    """Returns a random motivational quote."""
    return random.choice(QUOTES)


def get_fact():
    """Returns a random fun fact."""
    return random.choice(FACTS)