import ordspeed

valfritt = input("Skriv in ett ord ")
farten = input("Skriv in en snabbhet ")
valfritt2 = " " * len(valfritt) + valfritt


for x in valfritt2:
    ordspeed.scroll_text(valfritt2, farten)
    valfritt2 = valfritt2[1:]
