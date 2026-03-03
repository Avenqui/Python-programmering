import random

import funktion_1

lst = []

for x in range(1, 9):
    lst.append(random.randint(1, 100))

totalen = funktion_1.funktion_1(*lst)

print("Detta är slut summan", totalen)
