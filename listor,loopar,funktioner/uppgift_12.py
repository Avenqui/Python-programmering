nummer = 12303200158

string = str(nummer)
lst = ""

for x in string:
    if x == "0":
        lst = lst + "5"
    else:
        lst = lst + x

nya = int(lst)

print(nya)
