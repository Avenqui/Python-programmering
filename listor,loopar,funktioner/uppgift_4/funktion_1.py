import funktion_2


def funktion_1(tal1, tal2, tal3, tal4, tal5, tal6, tal7, tal8):
    a = tal1 + tal2
    b = tal3 + tal4
    c = tal5 + tal6
    d = tal7 + tal8

    totalen = funktion_2.funktion_2(a, b, c, d)

    print(
        "Funktion_1 har talen",
        a,
        b,
        c,
        d,
    )

    return totalen
