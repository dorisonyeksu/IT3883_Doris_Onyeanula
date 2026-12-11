# IT 3883 Final Exam - Sprint 1
# This program converts coin descriptions into a dollar amount.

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
    """Convert a sentence describing coins into a dollar amount."""
    total_cents = 0

    # Split the sentence into individual quantity and coin pairs.
    parts = sentence.split(" and ")

    for part in parts:
        words = part.strip().split()

        # Each part should contain a number followed by a coin name.
        quantity = int(words[0])
        denomination = words[1].lower()

        total_cents += quantity * COIN_VALUES[denomination]

    # Convert cents to dollars and display two decimal places.
    return f"{total_cents / 100:.2f}"


if __name__ == "__main__":
    user_sentence = input("Enter the coin amount: ")
    print(convert_coins(user_sentence))
