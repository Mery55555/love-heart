import tkinter as tk
import math
import random

root = tk.Tk()
root.title("Love Heart ❤️")
root.geometry("850x700")
root.configure(bg="#080808")

canvas = tk.Canvas(
    root,
    width=850,
    height=700,
    bg="#080808",
    highlightthickness=0
)
canvas.pack()

phrases = [
    "I love you", "Je t'aime", "Te amo",
    "Я тебя люблю", "Kocham cię",
    "Ich liebe dich", "Ti amo",
    "Ljubim te", "Seni seviyorum",
    "Nakupenda", "Volim te",
    "愛してる", "أحبك",
    "Ég elska þig", "Mahal kita",
    "Eu te amo", "사랑해",
    "T'estimo", "Ik hou van jou",
    "Мен сені жақсы көремін",
    "Я люблю тебя"
]

colors = ["#ff554d", "#ff665e", "#ff443d"]

# Heart shape
for y in range(-30, 31):
    for x in range(-40, 41):

        X = x / 28
        Y = -y / 22

        equation = (
            (X**2 + Y**2 - 1)**3
            - X**2 * Y**3
        )

        if equation <= 0:

            phrase = random.choice(phrases)

            px = 425 + x * 9
            py = 330 + y * 9

            canvas.create_text(
                px, py,
                text=phrase,
                fill=random.choice(colors),
                font=("Arial", random.randint(8, 10), "bold")
            )

root.mainloop()
