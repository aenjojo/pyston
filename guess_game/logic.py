import random

def generate_number(start = 1, end = 100):
    return random.randint(start, end)

def check_guess(secret, guess):
    if guess < secret:
        return "too low"
    elif guess > secret:
        return "too high"
    return "correct"