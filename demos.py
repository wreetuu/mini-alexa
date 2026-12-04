# demos.py
from datetime import datetime


def recommend_activity_by_time():
    """
    Rule-based decision demo: checks the current hour of the day and
    recommends a suitable activity using explicit if/elif/else rules.
    """
    now = datetime.now()
    hour = now.hour
    formatted_time = now.strftime("%I:%M %p")

    # Rule-based time-of-day classification
    if 5 <= hour < 12:
        period = "Morning"
        suggestion = "Review key concepts while your mind is fresh, or tackle a quick coding task."
    elif 12 <= hour < 17:
        period = "Afternoon"
        suggestion = "Work on steady practice problems or test out a feature in your project."
    elif 17 <= hour < 21:
        period = "Evening"
        suggestion = "Wrap up active study blocks, organize notes, or take a relaxing break."
    else:
        period = "Night"
        suggestion = "Wind down away from screens so you get solid rest for tomorrow."

    return (
        f"[Rule-Based Demo | {formatted_time} - {period}] "
        f"Rule triggered: hour={hour}. Recommendation: {suggestion}"
    )


def _read_binary_input(prompt_text, user_name):
    """Safely reads a 0 or 1 input without crashing on invalid entries."""
    raw = input(f"{user_name} ({prompt_text}): ").strip()
    if raw in ["0", "1"]:
        return int(raw)
    print("Assistant: Invalid input detected — defaulting this input to 0.")
    return 0


def run_perceptron_demo(user_name):
    """
    Simplified, non-trained perceptron demo:
    Decides whether to start a focused study session (1 = Yes, 0 = No)
    using fixed inputs (x1, x2), weights (w1, w2), and bias (b).
    """
    print("Assistant: [Perceptron Demo] Decision: Should you start a study block right now?")
    print("Assistant: Enter 1 for Yes or 0 for No:")

    # Inputs (x1, x2)
    x1 = _read_binary_input("Free time available? (1/0)", user_name)
    x2 = _read_binary_input("Feeling overly tired? (1/0)", user_name)

    # Fixed weights and bias (non-trained)
    w1 = 0.8
    w2 = -0.9
    bias = 0.1

    # Weighted sum plus bias
    weighted_sum = (x1 * w1) + (x2 * w2) + bias

    # Step activation function (threshold >= 0 -> 1, else -> 0)
    output = 1 if weighted_sum >= 0 else 0
    decision_label = "Yes — start a study block" if output == 1 else "No — skip or rest first"

    print(
        f"Assistant: Inputs -> x1={x1}, x2={x2} | "
        f"Weights -> w1={w1}, w2={w2} | Bias -> b={bias}"
    )
    print(
        f"Assistant: Calculation -> ({x1} * {w1}) + ({x2} * {w2}) + ({bias}) = {weighted_sum:.2f}"
    )
    print(f"Assistant: Output -> {output} ({decision_label})")