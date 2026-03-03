lst = ["a", "e", "i", "o", "u", "y", "å", "ä", "ö"]

mening = input(" Skriv in en mening ")

# för varje steg ska den kolla om en specifik vokal finns i variabeln, om den finns remova den vokalen och kolla nästa.
for x in lst:
    mening = mening.replace(x, "")


print(mening)


# x = "Hejsan hejsan hejsan"

# print(x.replace("a", "e"))

# # y = x.replace
