# calculator.py
import re

DIRECT_MATH_PATTERN = re.compile(
    r"(-?\d+(?:\.\d+)?)\s*([+\-*/×÷])\s*(-?\d+(?:\.\d+)?)"
)


def _format_result(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def _compute(num1, operator, num2):
    if operator == "+":
        return f"The result is {_format_result(num1 + num2)}"
    if operator == "-":
        return f"The result is {_format_result(num1 - num2)}"
    if operator == "*":
        return f"The result is {_format_result(num1 * num2)}"
    if operator == "/":
        if num2 == 0:
            return "I can't divide by zero — try a different number."
        return f"The result is {_format_result(num1 / num2)}"
    return "Please use one of these operators: +, -, ×, or ÷."


def is_math_expression(user_input):
    """Returns True if the input looks like a math question or expression."""
    text = user_input.lower().strip()

    if DIRECT_MATH_PATTERN.search(text):
        return True

    math_keywords = [
        "add",
        "sum",
        "plus",
        "subtract",
        "minus",
        "difference",
        "multiply",
        "times",
        "product",
        "divide",
        "divided",
    ]
    has_keyword = any(re.search(r"\b" + kw + r"\b", text) for kw in math_keywords)
    numbers = re.findall(r"-?\d+(?:\.\d+)?", text)
    return has_keyword and len(numbers) >= 2


def calculate(user_input):
    """
    Solves basic arithmetic (+, -, ×, ÷) whether written directly
    (e.g., '12 + 8', '4+5') or naturally (e.g., 'add 4 and 5',
    'whats the sum of 9 and 10', 'what 10 - 3', 'divide 20 by 4').
    """
    text = user_input.lower().strip()

    # 1. Check direct arithmetic anywhere in the text (e.g., "what 10 - 3" or "add 4+5")
    direct_match = DIRECT_MATH_PATTERN.search(text)
    if direct_match:
        num1 = float(direct_match.group(1))
        raw_op = direct_match.group(2)
        num2 = float(direct_match.group(3))
        op = raw_op.replace("×", "*").replace("÷", "/")
        return _compute(num1, op, num2)

    # 2. Extract numbers for natural language phrases
    numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]
    if len(numbers) < 2:
        return "Try typing something like: 25 + 17, add 4 and 5, or what 10 - 3"

    num1, num2 = numbers[0], numbers[1]

    # Handle "subtract X from Y" order carefully
    from_match = re.search(
        r"subtract\s+(-?\d+(?:\.\d+)?)\s+from\s+(-?\d+(?:\.\d+)?)", text
    )
    if from_match:
        sub_val = float(from_match.group(1))
        base_val = float(from_match.group(2))
        return _compute(base_val, "-", sub_val)

    # Handle "divide X by Y" / "X divided by Y"
    if re.search(r"\b(divide|divided)\b", text):
        return _compute(num1, "/", num2)

    # Handle multiplication phrases
    if re.search(r"\b(multiply|times|product)\b", text):
        return _compute(num1, "*", num2)

    # Handle subtraction phrases
    if re.search(r"\b(subtract|minus|difference)\b", text):
        return _compute(num1, "-", num2)

    # Handle addition phrases ("add 4 and 5", "whats the sum of 9 and 10", "4 plus 5")
    if re.search(r"\b(add|sum|plus)\b", text):
        return _compute(num1, "+", num2)

    return "Try typing something like: 25 + 17, add 4 and 5, or what 10 - 3"