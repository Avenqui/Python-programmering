lst = input("Skriv in in mening ")
asd = ""

for x in lst:
    if x.isupper():
        asd = asd + x
    else:
        continue

# fwt: off
print(" Du har", len(asd), "antal versaler")
