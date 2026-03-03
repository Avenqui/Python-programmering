nummer = int(input("Skriv in ett nummer "))

for tal in range(1, nummer):
    if tal % 2:
        print(tal)
    else:
        continue
