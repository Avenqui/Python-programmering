def censor(text: str, banned_words: list[str]):

    ord = ""
    lst = []
    hasse = ""
    mening = ""

    for x in text:
        if x == " ":
            lst.append(ord)
            ord = ""
        else:
            ord = ord + x

    for y in lst:
        hasse = y

        for z in banned_words:
            banned = z
            if hasse == banned:
                mening = mening + " *** "
            else:
                mening = mening + mening

    return mening


text = "Jag gillar att programmera i python"
banned_words = ["gillar", "python"]

print(censor(text, banned_words))
