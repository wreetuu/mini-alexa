# greetings.py
import random
import re


def get_user_name():
    """Asks the user for their name once at startup and greets them."""
    print("Assistant: Hi! I'm Mini Alexa. What's your name?")
    user_name = input("You: ").strip()

    if not user_name:
        user_name = "Friend"

    print(f"Assistant: Nice to meet you, {user_name}! Type 'help' to see what I can do.")
    return user_name


def _has_word(text, words):
    """Returns True if any reaction word/phrase appears cleanly in text."""
    for word in words:
        pattern = r"\b" + re.escape(word) + r"\b"
        if re.search(pattern, text):
            return True
    return False


def get_reaction_reply(user_input):
    """Returns a friendly reply when the user reacts or replies casually."""
    laughter_words = ["haha", "hahaha", "lol", "lmao", "hehe", "hehee", "funny"]
    reaction_words = [
        "oh",
        "ohh",
        "ohhh",
        "ohhhh",
        "woah",
        "whoa",
        "wow",
        "ooh",
        "oooh",
        "nice",
        "cool",
        "awesome",
        "great",
        "good",
        "amazing",
        "yay",
        "yayy",
        "yayyy",
        "yayyyy",
        "interesting",
        "true",
    ]
    acknowledgment_words = [
        "okay",
        "ok",
        "fine",
        "got it",
        "alright",
        "k",
        "hmm",
        "hmmm",
        "hmmmm",
        "yes",
        "yep",
        "yup",
        "sure",
        "no",
        "nope",
        "maybe",
        "idk",
        "i don't know",
    ]
    curious_words = ["who", "what", "why", "how"]
    thanks_words = [
        "thanks",
        "thank you",
        "thank u",
        "thankyou",
        "thx",
        "ty",
    ]

    if _has_word(user_input, laughter_words):
        return random.choice([
            "Glad that made you smile!",
            "Haha, I've got plenty more where that came from!",
            "Always happy to bring a little laugh to your day!",
        ])

    if _has_word(user_input, reaction_words):
        return random.choice([
            "Glad you liked it!",
            "Right? Always happy to help!",
            "Yay! What would you like to try next?",
        ])

    if _has_word(user_input, acknowledgment_words):
        return random.choice([
            "Sounds good! Let me know what you'd like to do next.",
            "Gotcha! Ready whenever you are.",
            "Cool, I'm right here if you need anything else.",
        ])

    if _has_word(user_input, curious_words):
        return random.choice([
            "Good question! Try typing 'help' to see the commands I can handle.",
            "Let's keep it simple—type 'help' if you want a list of what I can do!",
        ])

    if _has_word(user_input, thanks_words):
        return random.choice([
            "You're very welcome!",
            "Anytime! Let me know if you need anything else.",
            "Happy to help!",
        ])

    return None