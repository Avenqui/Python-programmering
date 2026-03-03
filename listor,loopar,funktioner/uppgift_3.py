tal = 20  # int(input("Skriv in ett tal "))


for x in range(1, tal):
    if x % 3 == 0 and x % 5 == 0:
        print("Tal: FizzBuzz")
    elif x % 3 == 0:
        print("Tal: Fizz")
    elif x % 5 == 0:
        print("Tal: Buzz")
    else:
        print("Tal:", x)
