import random

print("Gissa talet spelet")
print("Gissa på ett tal mellan 1-100")

secret_number = random.randint(1, 100)


while True:
    guess = int(input("Skriv in ett tal "))
    if guess == secret_number:
        print("Grattis! Du gissade på rätt nummer! Talet var " + str(guess))
        break

    elif guess > secret_number:
        print("Du gissade för högt")

    else:
        print("Du gissade för lågt")

print("Tack för att du spelade")
