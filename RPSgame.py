import tkinter as tk
import random

try:
    import winsound
    SOUND = True
except:
    SOUND = False
  
window = tk.Tk()
window.title("Rock Paper Scissors - Best of 5")
window.geometry("460x580")
window.configure(bg="#1e1e1e")

choices = ["Rock", "Paper", "Scissors"]
user_score = 0
computer_score = 0
MAX_WINS = 3

def play_sound(kind):
    if not SOUND:
        return
    try:
        if kind == "win":
            winsound.Beep(800, 200)
        elif kind == "lose":
            winsound.Beep(300, 300)
        elif kind == "tie":
            winsound.Beep(500, 200)
    except:
        pass

def play(user_choice):
    global user_score, computer_score

    if user_score == MAX_WINS or computer_score == MAX_WINS:
        return

    computer_choice = random.choice(choices)

    user_label.config(text=f"Your Choice: {user_choice}")
    computer_label.config(text=f"Computer Choice: {computer_choice}")
    result_label.config(text="Thinking...")

    window.after(300, lambda: decide_winner(user_choice, computer_choice))

def decide_winner(user_choice, computer_choice):
    global user_score, computer_score

    if user_choice == computer_choice:
        result = "🤝 Tie!"
        play_sound("tie")
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Scissors" and computer_choice == "Paper") or
        (user_choice == "Paper" and computer_choice == "Rock")
    ):
        result = "🎉 You Win!"
        user_score += 1
        play_sound("win")
    else:
        result = "😢 You Lose!"
        computer_score += 1
        play_sound("lose")

    result_label.config(text=result)
    score_label.config(
        text=f"You: {user_score}  |  Computer: {computer_score}"
    )

    if user_score == MAX_WINS:
        result_label.config(text="🏆 YOU WON THE MATCH!")
    elif computer_score == MAX_WINS:
        result_label.config(text="💀 COMPUTER WON THE MATCH!")

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    user_label.config(text="Your Choice:")
    computer_label.config(text="Computer Choice:")
    result_label.config(text="Make your move!")
    score_label.config(text="You: 0  |  Computer: 0")

tk.Label(
    window, text="✊✋✌ Rock Paper Scissors",
    font=("Segoe UI Semibold", 20),
    bg="#1e1e1e", fg="#f2c94c"
).pack(pady=10)

tk.Label(
    window, text="Best of 5 (First to 3 wins)",
    font=("Segoe UI", 11),
    bg="#1e1e1e", fg="white"
).pack()

user_label = tk.Label(
    window, text="Your Choice:",
    font=("Segoe UI", 12),
    bg="#1e1e1e", fg="white"
)
user_label.pack(pady=5)

computer_label = tk.Label(
    window, text="Computer Choice:",
    font=("Segoe UI", 12),
    bg="#1e1e1e", fg="white"
)
computer_label.pack()

result_label = tk.Label(
    window, text="Make your move!",
    font=("Segoe UI Semibold", 15),
    bg="#1e1e1e", fg="#27ae60"
)
result_label.pack(pady=15)

btn_frame = tk.Frame(window, bg="#1e1e1e")
btn_frame.pack(pady=10)

def make_button(text, color):
    return tk.Button(
        btn_frame, text=text,
        font=("Segoe UI Semibold", 12),
        width=12, height=2,
        bg=color, fg="black" if color == "#f2c94c" else "white",
        borderwidth=0,
        command=lambda: play(text)
    )

make_button("Rock", "#f2c94c").grid(row=0, column=0, padx=8, pady=8)
make_button("Paper", "#3498db").grid(row=0, column=1, padx=8, pady=8)
make_button("Scissors", "#e74c3c").grid(row=0, column=2, padx=8, pady=8)

score_label = tk.Label(
    window, text="You: 0  |  Computer: 0",
    font=("Segoe UI", 12),
    bg="#1e1e1e", fg="white"
)
score_label.pack(pady=15)

tk.Button(
    window, text="Reset Match",
    font=("Segoe UI", 11),
    bg="#6c757d", fg="white",
    width=16, borderwidth=0,
    command=reset_game
).pack(pady=10)

window.mainloop()
