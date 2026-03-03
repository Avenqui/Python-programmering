def scroll_text(text: str, speed: float):
    import os
    import time

    speed = float(speed)

    for i in text:
        time.sleep(1)
        os.system("clear")
        print(text)

        return
