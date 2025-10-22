from guess_game.logic import generate_number, check_guess
from guess_game.utils import get_int_input

def play_game():
    print("welcome to guess game")
    minNum = get_int_input("enter min: ")
    maxNum = get_int_input("enter max: ")
    secret = generate_number(minNum, maxNum)
    attempts = 0
    
    while True:
        guess = get_int_input(f"enter your guess ({minNum}-{maxNum}): ")
        attempts += 1
        result = check_guess(secret, guess)
        print (result)
        
        if result == "correct":
            print(f"you guessed it in {attempts} attempts")
            break
        
def main():
    while True:
        play_game()
        again = input("play again? (y/n): ").strip().lower()
        
        if (again != "y"):
            print("thank you for playing")
            break
        
if __name__ == "__main__":
    main()