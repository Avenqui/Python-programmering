import game_logic

secret_number = game_logic.generate_secret_number()

while True:
    user_guess = int(input("guess a number: "))
    result = game_logic.check_guess(secret_number, user_guess)
    print(result)
    if result == "Correct":
        break

print("Du gissade rätt")
