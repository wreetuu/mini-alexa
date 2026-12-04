# games.py
import random


def _get_hint(secret_number, hint_count):
    """Returns a progressive clue without revealing the secret number directly."""
    if hint_count == 1:
        parity = "even" if secret_number % 2 == 0 else "odd"
        return f"Hint 1: The secret number is an {parity} number."

    if hint_count == 2:
        low = max(1, secret_number - 3)
        high = min(20, secret_number + 3)
        return f"Hint 2: The secret number is between {low} and {high}."

    if secret_number % 5 == 0:
        return "Hint 3: The secret number is a multiple of 5."
    if secret_number % 3 == 0:
        return "Hint 3: The secret number is a multiple of 3."
    return "Hint 3: The secret number is NOT divisible by 3 or 5."


def play_guessing_game(user_name):
    """
    Runs a number-guessing game between 1 and 20 with a maximum of 5 attempts.
    Supports typing 'hint' for clues and safely handles invalid inputs.
    """
    secret_number = random.randint(1, 20)
    max_attempts = 5
    attempts_used = 0
    hint_count = 0

    print(
        f"Assistant: Let's play! I've picked a number between 1 and 20, {user_name}."
    )
    print(
        f"Assistant: You have {max_attempts} attempts to guess it "
        "(type 'hint' for a clue, or 'stop' to quit the game)."
    )

    while attempts_used < max_attempts:
        raw_guess = (
            input(f"{user_name} (Guess {attempts_used + 1}/{max_attempts}): ")
            .strip()
            .lower()
        )

        if raw_guess in ["stop", "quit", "exit"]:
            print(f"Assistant: Game stopped! The secret number was {secret_number}.")
            return

        if raw_guess == "hint":
            hint_count += 1
            print(f"Assistant: {_get_hint(secret_number, hint_count)}")
            continue

        # Validate that the input is an integer before converting
        if not raw_guess.isdigit():
            print("Assistant: Please enter a valid whole number between 1 and 20 (or 'hint').")
            continue

        guess = int(raw_guess)
        if guess < 1 or guess > 20:
            print("Assistant: Keep your guess between 1 and 20! That didn't count as an attempt.")
            continue

        attempts_used += 1

        if guess == secret_number:
            print(
                f"Assistant: Bullseye, {user_name}! You guessed {secret_number} in {attempts_used} attempt(s)!"
            )
            return
        elif guess < secret_number:
            print(f"Assistant: Too low! ({max_attempts - attempts_used} attempt(s) left)")
        else:
            print(f"Assistant: Too high! ({max_attempts - attempts_used} attempt(s) left)")

    print(
        f"Assistant: Out of attempts, {user_name}! The number I was thinking of was {secret_number}."
    )