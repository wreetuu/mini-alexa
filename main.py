"""
main.py - Entry point for the Mini Alexa offline console assistant.

Routes user text commands to modular standard-library features:
- greetings.py: session name capture and casual reaction responses
- datetime_utils.py: current date and time formatting
- calculator.py: arithmetic expression detection and evaluation
- entertainment.py: interactive two-step jokes, quotes, and fun facts
- games.py: number-guessing game with attempt limit and hints
- demos.py: rule-based time-of-day recommendation and non-trained perceptron demo
"""

import re

from greetings import get_user_name, get_reaction_reply
from datetime_utils import get_current_date, get_current_time
from calculator import calculate, is_math_expression
from entertainment import get_joke_pair, get_quote, get_fact
from games import play_guessing_game
from demos import recommend_activity_by_time, run_perceptron_demo


def has_word(text: str, word: str) -> bool:
    """Return True if a standalone word/phrase appears in normalized text."""
    return re.search(rf"\b{re.escape(word)}\b", text) is not None


def print_help() -> None:
    """Print available commands and brief descriptions."""
    print("Assistant: Here are some commands you can try:")
    print("  - date                    show today's date")
    print("  - time                    show current time")
    print("  - 25 + 17 / add 4 & 5     solve basic arithmetic (+, -, ×, ÷)")
    print("  - joke                    start an interactive joke")
    print("  - quote                   share a motivational quote")
    print("  - fact                    share a fun fact")
    print("  - game / guess            play the number-guessing game (supports 'hint')")
    print("  - activity / recommend    get a time-of-day activity suggestion")
    print("  - perceptron              run a simplified non-trained perceptron demo")
    print("  - help                    show this list")
    print("  - exit                    quit the assistant")


def main() -> None:
    """Run the main assistant loop until the user exits."""
    user_name = get_user_name()

    while True:
        try:
            user_input = input(f"{user_name}: ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print(f"\nAssistant: Goodbye, {user_name}! Have a great day.")
            break

        if user_input in ("exit", "quit", "bye"):
            print(f"Assistant: Goodbye, {user_name}! Have a great day.")
            break

        elif user_input == "help" or has_word(user_input, "help"):
            print_help()

        elif has_word(user_input, "date"):
            print(f"Assistant: {get_current_date()}")

        elif has_word(user_input, "time"):
            print(f"Assistant: {get_current_time()}")

        elif is_math_expression(user_input) or has_word(user_input, "calculate"):
            print(f"Assistant: {calculate(user_input)}")

        elif has_word(user_input, "joke"):
            setup, punchline = get_joke_pair()
            print(f"Assistant: {setup}")
            try:
                follow_up = input(f"{user_name}: ").strip().lower()
            except (KeyboardInterrupt, EOFError):
                print(f"\nAssistant: Haha, here's the punchline — {punchline}")
                print(f"Assistant: Goodbye, {user_name}! Have a great day.")
                break

            if has_word(follow_up, "why") or "who" in follow_up or "what" in follow_up:
                print(f"Assistant: {punchline}")
            else:
                print(f"Assistant: Haha, here's the punchline anyway — {punchline}")

        elif has_word(user_input, "quote") or has_word(user_input, "motivate"):
            print(f"Assistant: {get_quote()}")

        elif has_word(user_input, "fact"):
            print(f"Assistant: {get_fact()}")

        elif has_word(user_input, "game") or has_word(user_input, "guess"):
            play_guessing_game(user_name)

        elif has_word(user_input, "activity") or has_word(user_input, "recommend"):
            print(f"Assistant: {recommend_activity_by_time()}")

        elif has_word(user_input, "perceptron"):
            run_perceptron_demo(user_name)

        else:
            reaction_reply = get_reaction_reply(user_input)
            if reaction_reply:
                print(f"Assistant: {reaction_reply}")
            else:
                print(
                    f"Assistant: I'm not sure I understood that, {user_name} — type 'help' to see what I can do."
                )


if __name__ == "__main__":
    main()