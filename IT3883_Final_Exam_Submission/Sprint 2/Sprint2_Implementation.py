# IT 3883 Final Exam - Sprint 2
# This improved program converts coin descriptions into a dollar amount.
# It also handles extra spaces, capitalization, optional ending punctuation,
# and invalid input.

import re

COIN_VALUES = {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25
}

def convert_coins(sentence):
    """Return the coin total as a dollar amount with two decimal places."""
    if not sentence or not sentence.strip():
        raise ValueError("Please enter a coin description.")

    # Remove optional sentence-ending punctuation and normalize spaces.
    cleaned_sentence = sentence.strip().rstrip(".!?")
    parts = re.split(r"\s+and\s+", cleaned_sentence, flags=re.IGNORECASE)

    total_cents = 0

    for part in parts:
        words = part.strip().split()

        # Check that each coin pair has exactly a quantity and denomination.
        if len(words) != 2:
            raise ValueError("Use a number followed by a coin name.")

        if not words[0].isdigit():
            raise ValueError("The quantity must be a whole number.")

        quantity = int(words[0])
        denomination = words[1].lower()

        if denomination not in COIN_VALUES:
            raise ValueError(f"Unknown coin denomination: {words[1]}")

        total_cents += quantity * COIN_VALUES[denomination]

    return f"{total_cents / 100:.2f}"


if __name__ == "__main__":
    user_sentence = input("Enter the coin amount: ")

    try:
        amount = convert_coins(user_sentence)
        print(f"${amount}")
    except ValueError as error:
        print(f"Input error: {error}")
