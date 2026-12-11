import random
from tkinter import Button, Label, Tk
POSSIBLE_ACTIONS = ("rock", "paper", "scissors")
window = Tk()
window.title("Rock Paper Scissors Game")
window.geometry("400x400")
result_label = Label(window, text="Choose rock, paper, or scissors", wraplength=350)
result_label.pack(pady=20)
def play_game(user_choice):
    computer_choice = random.choice(POSSIBLE_ACTIONS)
    if user_choice == computer_choice:
        result = f"Both chose {user_choice}. It is a tie!"
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        result = f"You chose {user_choice}, computer chose {computer_choice}. You win!"
    else:
        result = f"You chose {user_choice}, computer chose {computer_choice}. You lose."
    result_label.config(text=result)
for choice in POSSIBLE_ACTIONS:
    Button(
        window,
        text=choice.capitalize(),
        width=12,
        command=lambda selected=choice: play_game(selected),
    ).pack(pady=5)
window.mainloop()