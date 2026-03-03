import funktion_1

lst = []

while len(lst) < 3:
    lst.append(input("Skriv in ett ord "))

funktion_1.concat(*lst)
