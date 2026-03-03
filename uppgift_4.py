temperatur = [37.0, 37.8, 39.2, 38.5, 36, 9]

for char in temperatur:
    if char > 39:
        print(" hösta temperaturen är " + str(char))
    if char > 38 and char < 39:
        print("Näst högsta temperaturen är " + str(char))
