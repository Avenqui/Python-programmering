import random
import time


def showcard(cardnumber):
    cards = ["🂡", "🂢", "🂣", "🂤", "🂥", "🂦", "🂧", "🂨", "🂩", "🂪"]
    return cards[cardnumber - 1]


dealer_sum = random.randint(1, 10) + random.randint(1, 10)
player_sum = random.randint(1, 10) + random.randint(1, 10)

print("------------")
print(str(dealer_sum) + " Dealerns kort")
print("------------")
print(str(player_sum) + " Spelarens kort")


while True:
    print("tryck 1 för att dra ett till kort")
    print("tryck 2 för att stanna")
    hit = int(input())
    tjock = 0
    if hit == 1:
        nextcard = random.randint(1, 10)
        print("Du drog " + showcard(nextcard))
        player_sum = player_sum + nextcard
        print("Du har nu totalt " + str(player_sum))
        if player_sum > 21:
            # print("Du vart tjock och har förlorat ")
            tjock = 1
            break

    elif hit == 2:
        print("Du valde att stanna på " + str(player_sum))
        break

while tjock != 1:
    print("Dealern har " + str(dealer_sum))
    if dealer_sum < 17:
        time.sleep(2)
        print("Dealern drar ett kort ")
        time.sleep(2)
        dealer_sum = dealer_sum + random.randint(1, 10)

        if dealer_sum > 21:
            print("Dealern har " + str(dealer_sum))
            print("Dealern är tjock")
            break
    else:
        print("Dealern stannar på " + str(dealer_sum))
        break

time.sleep(4)

if tjock == 0:
    if (dealer_sum >= player_sum) and (dealer_sum <= 21):
        print("Du förlorade")
    else:
        print("DU VANN!!!!")
else:
    print("Du vart tjock och förlorade")
