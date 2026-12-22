import os
import time
import datetime

NEW_YEAR = 2027
CLOCK = 0.01

class Number:
    def __init__(self, fontdata: list, value):
        self.fontdata = fontdata
        self.value = value

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Numbers ━┃┏┓┗┛┣┫┳┻╋
NUMBERS = [
    Number(["┏┓", "┃┃", "┗┛"], 0),
    Number([" ┃", " ┃", " ┃"], 1),
    Number(["━┓", "┏┛", "┗━"], 2),
    Number(["━┓", "━┫", "━┛"], 3),
    Number(["┃┃", "┗┫", " ┃"], 4),
    Number(["┏━", "┗┓", "━┛"], 5),
    Number(["┏━", "┣┓", "┗┛"], 6),
    Number(["━┓", " ┃", " ┃"], 7),
    Number(["┏┓", "┣┫", "┗┛"], 8),
    Number(["┏┓", "┗┫", "━┛"], 9),
    Number(["  ", "  ", "  "], 10),
    Number(["  ", "  ", " ●"], 11)
]

def draw_number(value, color):
    for i in range(3):
        for c in str(value):
            try:
                ch = int(c)
            except ValueError:
                if c == '.':
                    ch = 11
                else:
                    ch = 10
            color_code = {
                "red": "\x1b[31m",
                "green": "\x1b[32m",
                "yellow": "\x1b[33m",
                "blue": "\x1b[34m",
                "magenta": "\x1b[35m",
                "cyan": "\x1b[36m",
                "white": "\x1b[37m"
            }.get(color, "\x1b[37m")  # Default to white if color not found
            print(f"{color_code}{NUMBERS[ch].fontdata[i]}\x1b[0m", end=" ")
        print()

def main():
    while True:
        clear()
        draw_number(datetime.datetime.now().strftime("%Y %m %d %H %M %S.%f"), "green")
        print("Seconds until next year:") 
        dt1 = datetime.datetime.now()
        dt2 = datetime.datetime(NEW_YEAR, 1, 1)
        diff = dt2 - dt1
        seconds = diff.total_seconds()
        if seconds < 600000:
            draw_number(seconds, "red")
        else:
            draw_number(seconds, "yellow")
        if seconds <= 0:
            print(f"\033[35mHappy New Year and have a great {NEW_YEAR}!!!\033[0m")
            break
        time.sleep(CLOCK)

if __name__ == "__main__":
    main()

"""
"""
Happy New Year and have a great 2027!!!
━┓ ┏┓ ━┓ ┏━
┏┛ ┃┃ ┏┛ ┣┓
┗━ ┗┛ ┗━ ┗┛
     ┃
     ┃
     ▼
━┓ ┏┓ ━┓ ━┓
┏┛ ┃┃ ┏┛  ┃
┗━ ┗┛ ┗━  ┃
"""