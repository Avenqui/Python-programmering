import funktion_1

name = input("Vad heter du? ")

ja = int(
    input(
        "Vill du även ange hur gammal du är? Om ja tryck 1 + enter annars tryck på valfri tangent + enter "
    )
)

if ja == 1:
    age = int(input("Skriv hur gammal du är "))
    funktion_1.inkage(name, age, greeting="Hej")
else:
    funktion_1.greet(name, greeting="Hello")
