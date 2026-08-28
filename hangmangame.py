import tkinter as tk
import random
import math
import json
import os

# window settings
W = 430
H = 800

root = tk.Tk()
root.title("THE LOST WORD")
root.geometry(f"{W}x{H}")
root.resizable(False, False)
root.configure(bg="#080B14")

canvas = tk.Canvas(
    root,
    width=W,
    height=H,
    bg="#080B14",
    highlightthickness=0
)
canvas.pack()

# game colors
BG = "#080B14"
CARD = "#111725"
CARD2 = "#171E2E"
WHITE = "#F7F8FC"
TEXT = "#B9C3D6"
MUTED = "#657086"
BLUE = "#5B8CFF"
CYAN = "#43D9FF"
GREEN = "#42D392"
RED = "#FF5570"
YELLOW = "#FFD166"
PURPLE = "#A875FF"

# words used in the game
WORDS = [
    ("PYTHON", "PROGRAMMING", "A popular programming language."),
    ("ROBOT", "TECHNOLOGY", "A machine that can perform different tasks."),
    ("NETWORK", "COMPUTING", "A system that connects computers together."),
    ("DATABASE", "COMPUTING", "A collection of stored information."),
    ("ALGORITHM", "COMPUTING", "A step-by-step way to solve a problem."),
    ("KEYBOARD", "HARDWARE", "A device used to enter text."),
    ("INTERNET", "TECHNOLOGY", "A worldwide network of computers."),
    ("ENCRYPTION", "SECURITY", "A way of protecting information."),
    ("JAVASCRIPT", "WEB", "A programming language used on websites."),
    ("COMPUTER", "TECHNOLOGY", "A machine that processes information.")
]

# save player progress in this file
SAVE_FILE = "mobile_hangman_data.json"


def load_data():
    # load saved progress if the file exists
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as file:
                return json.load(file)
        except:
            pass

    return {
        "xp": 0,
        "best": 0,
        "wins": 0
    }


def save_data():
    # save the player's progress
    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=4)


data = load_data()

word = ""
category = ""
clue = ""

# letters guessed in the current game
guessed = set()

wrong = 0
max_wrong = 6

score = 0
combo = 0
coins = 50
time_left = 60

level = 1
game_running = False

particles = []


# create stars for the background
stars = []

for i in range(60):
    stars.append([
        random.randint(0, W),
        random.randint(0, H),
        random.uniform(0.2, 0.7),
        random.choice([1, 1, 2])
    ])


def animate_background():
    # move the stars slowly
    canvas.delete("stars")

    for star in stars:
        star[1] -= star[2]

        if star[1] < 0:
            star[1] = H

        size = star[3]

        canvas.create_oval(
            star[0],
            star[1],
            star[0] + size,
            star[1] + size,
            fill="#26314A",
            outline="",
            tags="stars"
        )

    root.after(50, animate_background)


def make_particles(x, y, color):
    # create small dots for the animation
    for i in range(30):
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(1, 5)

        particles.append([
            x,
            y,
            math.cos(angle) * speed,
            math.sin(angle) * speed,
            random.randint(20, 40),
            color
        ])


def animate_particles():
    # move the particles on the screen
    canvas.delete("particles")

    for particle in particles[:]:
        particle[0] += particle[2]
        particle[1] += particle[3]
        particle[3] += 0.05
        particle[4] -= 1

        if particle[4] <= 0:
            particles.remove(particle)
            continue

        canvas.create_oval(
            particle[0] - 2,
            particle[1] - 2,
            particle[0] + 2,
            particle[1] + 2,
            fill=particle[5],
            outline="",
            tags="particles"
        )

    root.after(30, animate_particles)


# ---------------- START SCREEN ----------------

def show_start_screen():
    # show the first screen when the game opens
    canvas.delete("all")

    canvas.create_text(
        W // 2,
        130,
        text="THE LOST WORD",
        fill=WHITE,
        font=("Segoe UI", 27, "bold")
    )

    canvas.create_text(
        W // 2,
        170,
        text="WORD ADVENTURE",
        fill=CYAN,
        font=("Consolas", 10, "bold")
    )

    # lock icon
    canvas.create_oval(
        185,
        245,
        245,
        305,
        outline=CYAN,
        width=4
    )

    canvas.create_rectangle(
        193,
        270,
        237,
        310,
        outline=CYAN,
        width=4
    )

    canvas.create_text(
        W // 2,
        355,
        text="FIND THE HIDDEN",
        fill=WHITE,
        font=("Segoe UI", 17, "bold")
    )

    canvas.create_text(
        W // 2,
        385,
        text="WORD",
        fill=CYAN,
        font=("Segoe UI", 17, "bold")
    )

    canvas.create_text(
        W // 2,
        455,
        text=f"BEST SCORE  {data['best']}",
        fill=YELLOW,
        font=("Consolas", 11, "bold")
    )

    play_button = tk.Button(
        root,
        text="▶  PLAY NOW",
        font=("Segoe UI", 12, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        padx=35,
        pady=12,
        cursor="hand2",
        command=new_game
    )

    canvas.create_window(
        W // 2,
        525,
        window=play_button
    )

    canvas.create_text(
        W // 2,
        650,
        text="Guess the word • Earn XP • Beat your score",
        fill=MUTED,
        font=("Segoe UI", 8)
    )


# ---------------- GAME UI ----------------

def create_game_ui():
    # create the main game screen
    canvas.delete("all")

    canvas.create_text(
        W // 2,
        35,
        text="THE LOST WORD",
        fill=WHITE,
        font=("Segoe UI", 21, "bold")
    )

    canvas.create_text(
        W // 2,
        61,
        text="WORD ADVENTURE",
        fill=CYAN,
        font=("Consolas", 8, "bold")
    )

    # player details
    canvas.create_text(
        30,
        100,
        text="LEVEL",
        anchor="w",
        fill=MUTED,
        font=("Segoe UI", 8, "bold")
    )

    canvas.create_text(
        125,
        100,
        text="XP",
        anchor="w",
        fill=MUTED,
        font=("Segoe UI", 8, "bold")
    )

    canvas.create_text(
        230,
        100,
        text="COINS",
        anchor="w",
        fill=MUTED,
        font=("Segoe UI", 8, "bold")
    )

    canvas.create_text(
        330,
        100,
        text="TIME",
        anchor="w",
        fill=MUTED,
        font=("Segoe UI", 8, "bold")
    )

    global level_text
    global xp_text
    global coin_text
    global time_text

    level_text = canvas.create_text(
        30,
        120,
        text="01",
        anchor="w",
        fill=WHITE,
        font=("Consolas", 13, "bold")
    )

    xp_text = canvas.create_text(
        125,
        120,
        text=str(data["xp"]),
        anchor="w",
        fill=PURPLE,
        font=("Consolas", 13, "bold")
    )

    coin_text = canvas.create_text(
        230,
        120,
        text=str(coins),
        anchor="w",
        fill=YELLOW,
        font=("Consolas", 13, "bold")
    )

    time_text = canvas.create_text(
        330,
        120,
        text=str(time_left),
        anchor="w",
        fill=CYAN,
        font=("Consolas", 13, "bold")
    )

    # time progress bar
    canvas.create_rectangle(
        30,
        145,
        400,
        151,
        fill="#20283A",
        outline=""
    )

    global progress_bar

    progress_bar = canvas.create_rectangle(
        30,
        145,
        30,
        151,
        fill=BLUE,
        outline=""
    )

    # word card
    canvas.create_rectangle(
        20,
        175,
        410,
        440,
        fill=CARD,
        outline="#202A40",
        width=2
    )

    canvas.create_text(
        W // 2,
        200,
        text="CATEGORY",
        fill=MUTED,
        font=("Segoe UI", 8, "bold")
    )

    global category_text
    global word_text

    category_text = canvas.create_text(
        W // 2,
        222,
        text="",
        fill=CYAN,
        font=("Consolas", 11, "bold")
    )

    word_text = canvas.create_text(
        W // 2,
        390,
        text="",
        fill=WHITE,
        font=("Consolas", 23, "bold")
    )

    # clue
    canvas.create_rectangle(
        20,
        455,
        410,
        535,
        fill=CARD,
        outline="#202A40",
        width=2
    )

    canvas.create_text(
        35,
        475,
        text="CLUE",
        anchor="w",
        fill=YELLOW,
        font=("Segoe UI", 9, "bold")
    )

    global clue_text
    global status_text

    clue_text = canvas.create_text(
        35,
        505,
        text="",
        anchor="w",
        width=350,
        fill=TEXT,
        font=("Segoe UI", 9)
    )

    status_text = canvas.create_text(
        W // 2,
        555,
        text="CHOOSE A LETTER",
        fill=MUTED,
        font=("Consolas", 9, "bold")
    )

    # create the letter buttons
    global keyboard_frame
    keyboard_frame = tk.Frame(root, bg=BG)

    canvas.create_window(
        W // 2,
        660,
        window=keyboard_frame
    )

    create_keyboard()

    # hint button
    global intel_button

    intel_button = tk.Button(
        root,
        text="INTEL  15",
        font=("Consolas", 9, "bold"),
        bg="#1B2233",
        fg=YELLOW,
        activebackground=YELLOW,
        activeforeground=BG,
        relief="flat",
        cursor="hand2",
        command=use_hint
    )

    canvas.create_window(
        215,
        745,
        window=intel_button
    )


def create_keyboard():
    # make a button for each letter
    global buttons

    buttons = {}

    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    index = 0

    for row in range(3):

        for col in range(9):

            if index >= 26:
                break

            letter = letters[index]

            button = tk.Button(
                keyboard_frame,
                text=letter,
                width=3,
                height=1,
                font=("Consolas", 10, "bold"),
                bg=CARD2,
                fg=TEXT,
                activebackground=BLUE,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda x=letter: guess(x)
            )

            button.grid(
                row=row,
                column=col,
                padx=3,
                pady=4
            )

            buttons[letter] = button

            index += 1


def update_word():
    # show guessed letters and hide the others
    result = ""

    for letter in word:

        if letter in guessed:
            result += letter + " "
        else:
            result += "_ "

    canvas.itemconfig(
        word_text,
        text=result.strip()
    )


def update_stats():
    # update the game details on screen
    canvas.itemconfig(
        xp_text,
        text=str(data["xp"])
    )

    canvas.itemconfig(
        coin_text,
        text=str(coins)
    )

    canvas.itemconfig(
        time_text,
        text=str(time_left)
    )

    progress = wrong / max_wrong

    canvas.coords(
        progress_bar,
        30,
        145,
        30 + (370 * progress),
        151
    )


def set_status(text, color=MUTED):
    # show a message to the player
    canvas.itemconfig(
        status_text,
        text=text,
        fill=color
    )


# ---------------- CHARACTER ----------------

def draw_character():
    # draw the game character
    canvas.delete("character")

    cx = 215
    cy = 290

    # draw the face
    if wrong >= 1:

        canvas.create_oval(
            cx - 45,
            cy - 45,
            cx + 45,
            cy + 45,
            outline=CYAN,
            width=4,
            tags="character"
        )

        # eyes
        canvas.create_oval(
            cx - 25,
            cy - 10,
            cx - 15,
            cy,
            fill=RED,
            outline="",
            tags="character"
        )

        canvas.create_oval(
            cx + 15,
            cy - 10,
            cx + 25,
            cy,
            fill=RED,
            outline="",
            tags="character"
        )

    # draw the body
    if wrong >= 2:

        canvas.create_line(
            cx,
            cy + 45,
            cx,
            cy + 100,
            fill=CYAN,
            width=5,
            tags="character"
        )

    # draw the arms
    if wrong >= 3:

        canvas.create_line(
            cx,
            cy + 60,
            cx - 55,
            cy + 95,
            fill=CYAN,
            width=5,
            tags="character"
        )

    if wrong >= 4:

        canvas.create_line(
            cx,
            cy + 60,
            cx + 55,
            cy + 95,
            fill=CYAN,
            width=5,
            tags="character"
        )

    # draw the legs
    if wrong >= 5:

        canvas.create_line(
            cx,
            cy + 100,
            cx - 40,
            cy + 140,
            fill=CYAN,
            width=5,
            tags="character"
        )

    if wrong >= 6:

        canvas.create_line(
            cx,
            cy + 100,
            cx + 40,
            cy + 140,
            fill=CYAN,
            width=5,
            tags="character"
        )


# ---------------- GAME LOGIC ----------------

def use_hint():
    global coins

    if not game_running:
        return

    if coins < 15:

        set_status(
            "NOT ENOUGH COINS",
            RED
        )

        return

    hidden = [
        letter for letter in word
        if letter not in guessed
    ]

    if not hidden:
        return

    coins -= 15

    letter = random.choice(hidden)

    guessed.add(letter)

    set_status(
        "INTEL → " + letter,
        YELLOW
    )

    make_particles(
        215,
        500,
        YELLOW
    )

    update_word()
    update_stats()
    check_game()


def guess(letter):

    global wrong
    global score
    global combo
    global coins

    if not game_running:
        return

    if letter in guessed:
        return

    guessed.add(letter)

    # correct letters give points
    if letter in word:

        combo += 1

        points = 10 + combo * 5

        score += points

        coins += 3

        buttons[letter].config(
            bg=GREEN,
            fg=BG,
            state="disabled"
        )

        set_status(
            f"CORRECT  +{points}",
            GREEN
        )

        make_particles(
            215,
            390,
            GREEN
        )

    else:

        # wrong guesses reduce the chances
        wrong += 1

        combo = 0

        buttons[letter].config(
            bg=RED,
            fg=WHITE,
            state="disabled"
        )

        set_status(
            "WRONG LETTER",
            RED
        )

        make_particles(
            215,
            300,
            RED
        )

    update_word()
    update_stats()
    draw_character()

    check_game()


def check_game():
    # check if the game is over

    if all(
        letter in guessed
        for letter in word
    ):
        win()
        return

    if wrong >= max_wrong:
        lose()


def countdown():
    global time_left

    if not game_running:
        return

    time_left -= 1

    update_stats()

    if time_left <= 0:
        lose()
        return

    root.after(
        1000,
        countdown
    )


# ---------------- RESULT SCREEN ----------------

def result_screen(won):

    global game_running

    game_running = False

    canvas.create_rectangle(
        0,
        0,
        W,
        H,
        fill="#05070D",
        stipple="gray50",
        outline="",
        tags="result"
    )

    if won:

        title = "YOU FOUND IT!"
        color = GREEN
        subtitle = "THE LOST WORD IS YOURS"

    else:

        title = "MISSION FAILED"
        color = RED
        subtitle = "BETTER LUCK NEXT TIME"

    canvas.create_text(
        W // 2,
        240,
        text=title,
        fill=color,
        font=("Segoe UI", 28, "bold"),
        tags="result"
    )

    canvas.create_text(
        W // 2,
        285,
        text=subtitle,
        fill=WHITE,
        font=("Segoe UI", 11),
        tags="result"
    )

    canvas.create_text(
        W // 2,
        330,
        text=word,
        fill=CYAN,
        font=("Consolas", 25, "bold"),
        tags="result"
    )

    canvas.create_text(
        W // 2,
        375,
        text=f"SCORE   {score}",
        fill=YELLOW,
        font=("Consolas", 12, "bold"),
        tags="result"
    )

    again = tk.Button(
        root,
        text="PLAY AGAIN",
        font=("Consolas", 10, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        padx=30,
        pady=10,
        command=new_game
    )

    canvas.create_window(
        W // 2,
        430,
        window=again,
        tags="result"
    )


def win():

    global score

    bonus = time_left + combo * 10

    score += bonus

    data["xp"] += score
    data["wins"] += 1

    if score > data["best"]:
        data["best"] = score

    save_data()

    make_particles(
        W // 2,
        350,
        GREEN
    )

    result_screen(True)


def lose():

    # show the lose screen
    result_screen(False)


def new_game():

    global word
    global category
    global clue
    global guessed
    global wrong
    global score
    global combo
    global coins
    global time_left
    global game_running
    global level

    canvas.delete("result")

    selected = random.choice(WORDS)

    # pick a new word
    word = selected[0]
    category = selected[1]
    clue = selected[2]

    guessed = set()
    wrong = 0
    score = 0
    combo = 0
    coins = 50
    time_left = 60

    level += 1
    game_running = True

    create_game_ui()

    canvas.itemconfig(
        level_text,
        text=f"{level:02d}"
    )

    canvas.itemconfig(
        category_text,
        text=category
    )

    canvas.itemconfig(
        clue_text,
        text=clue
    )

    update_word()
    update_stats()
    draw_character()

    set_status(
        "CHOOSE A LETTER",
        MUTED
    )

    countdown()


def physical_keyboard(event):
    # allow the player to type letters too
    key = event.keysym.upper()

    if key in buttons:
        guess(key)


# keyboard controls
root.bind(
    "<KeyPress>",
    physical_keyboard
)

# start the background animations
animate_background()
animate_particles()

# show the start screen first
show_start_screen()

root.mainloop()