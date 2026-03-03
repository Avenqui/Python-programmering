print("Skriv in 2 tal så ska vi se vilket som är stört ")

tal1 = float(input(" Skriv in ditt första tal "))
tal2 = float(input(" Skriv in ditt andra tal "))

if tal1 > tal2:
    print(" Ditt första tal är störst ")
elif tal1 < tal2:
    print(" Ditt andra tal är störst ")
else:
    print(" båda talen är lika stora ")
