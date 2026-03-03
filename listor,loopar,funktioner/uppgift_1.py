import os
import time

ord = input("Skriv in ett ord ")
text = " " * len(ord) + ord

while True:
    for i in range(len(text) + 1):
        os.system("clear")
        print(text[i:])
        time.sleep(1.0)
