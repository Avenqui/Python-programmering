def generate_secret_number():
    import random

    return random.randint(1, 100)


def check_guess(secret, guess):
    if guess < secret:
        return "Too low"
    elif guess > secret:
        return "Too high"
    else:
        return "Correct"
