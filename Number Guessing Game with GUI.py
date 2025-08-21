import tkinter as tk
import random

# Generate a random number
number_to_guess = random.randint(1, 100)

def check_guess():
    guess = int(entry.get())
    if guess == number_to_guess:
        result_label.config(text="🎉 Correct! You guessed it!")
    elif guess < number_to_guess:
        result_label.config(text="Too low! Try again.")
    else:
        result_label.config(text="Too high! Try again.")

# GUI setup
root = tk.Tk()
root.title("Number Guessing Game")

tk.Label(root, text="Guess a number between 1 and 100").pack(pady=10)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Check", command=check_guess).pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
