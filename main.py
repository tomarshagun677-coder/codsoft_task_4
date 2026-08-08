import tkinter as tk
import random

# ------------------ Game Variables ------------------

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0


# ------------------ Game Function ------------------

def play_game(user_choice):

    global user_score, computer_score

    computer_choice = random.choice(choices)

    # Display choices
    user_choice_label.config(text=f"You chose: {user_choice}")
    computer_choice_label.config(text=f"Computer chose: {computer_choice}")

    # Game logic
    if user_choice == computer_choice:
        result_label.config(text="🤝 It's a Tie!")

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_label.config(text="🎉 You Win!")
        user_score += 1

    else:
        result_label.config(text="😔 Computer Wins!")
        computer_score += 1

    # Update score
    score_label.config(
        text=f"Your Score: {user_score}     Computer Score: {computer_score}"
    )


# ------------------ Reset Function ------------------

def reset_game():

    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_choice_label.config(text="You chose: -")
    computer_choice_label.config(text="Computer chose: -")
    result_label.config(text="Choose Rock, Paper or Scissors!")
    score_label.config(text="Your Score: 0     Computer Score: 0")


# ------------------ Main Window ------------------

window = tk.Tk()

window.title("Rock Paper Scissors")
window.geometry("500x550")
window.resizable(False, False)


# ------------------ Heading ------------------

title_label = tk.Label(
    window,
    text="🪨 ROCK PAPER SCISSORS ✂️",
    font=("Arial", 22, "bold")
)

title_label.pack(pady=25)


instruction_label = tk.Label(
    window,
    text="Choose your move:",
    font=("Arial", 14)
)

instruction_label.pack(pady=10)


# ------------------ Buttons ------------------

button_frame = tk.Frame(window)
button_frame.pack(pady=15)

rock_button = tk.Button(
    button_frame,
    text="🪨 Rock",
    font=("Arial", 13, "bold"),
    width=10,
    command=lambda: play_game("Rock")
)

rock_button.grid(row=0, column=0, padx=5)


paper_button = tk.Button(
    button_frame,
    text="📄 Paper",
    font=("Arial", 13, "bold"),
    width=10,
    command=lambda: play_game("Paper")
)

paper_button.grid(row=0, column=1, padx=5)


scissors_button = tk.Button(
    button_frame,
    text="✂️ Scissors",
    font=("Arial", 13, "bold"),
    width=10,
    command=lambda: play_game("Scissors")
)

scissors_button.grid(row=0, column=2, padx=5)


# ------------------ Result Section ------------------

user_choice_label = tk.Label(
    window,
    text="You chose: -",
    font=("Arial", 14)
)

user_choice_label.pack(pady=15)


computer_choice_label = tk.Label(
    window,
    text="Computer chose: -",
    font=("Arial", 14)
)

computer_choice_label.pack(pady=5)


result_label = tk.Label(
    window,
    text="Choose Rock, Paper or Scissors!",
    font=("Arial", 17, "bold")
)

result_label.pack(pady=25)


# ------------------ Score ------------------

score_label = tk.Label(
    window,
    text="Your Score: 0     Computer Score: 0",
    font=("Arial", 14, "bold")
)

score_label.pack(pady=15)


# ------------------ Reset Button ------------------

reset_button = tk.Button(
    window,
    text="🔄 Reset Game",
    font=("Arial", 12, "bold"),
    width=15,
    command=reset_game
)

reset_button.pack(pady=20)


# ------------------ Exit Button ------------------

exit_button = tk.Button(
    window,
    text="❌ Exit",
    font=("Arial", 11),
    width=10,
    command=window.destroy
)

exit_button.pack()


# ------------------ Start GUI ------------------

window.mainloop()
