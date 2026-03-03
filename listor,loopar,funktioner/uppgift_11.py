string = "asdlk12@3lk@12@3lk53"
nummer = ""
bokstaver = ""
special = ""

for x in string:
    if x.isdigit():
        nummer = nummer + x
    elif x.isalpha():
        bokstaver = bokstaver + x
    else:
        special = special + x
        continue

nummerlst = []

for y in nummer:
    nummerlst.append(int(y))

print(nummerlst)
total = 0

for z in nummerlst:
    total = total + z

print(total)

print("Ska bara vara bokstäver: ", bokstaver)
print("Ska bara vara nummer: ", nummer)
print("Ska vara alla andra tecken", special)
