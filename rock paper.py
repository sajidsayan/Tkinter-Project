import tkinter as tk
import random

def play(user_choice):
    options = ["Rock", "Paper", "Scissor"]
    comp_choice = random.choice(options)
    result = ""
    if user_choice == comp_choice:
        result = "Draw"
    elif (user_choice == "Rock" and comp_choice == "Scissor") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissor" and comp_choice == "Paper"):
        result = "You Win"
    else:
        result = "You Lose"
    result_label.config(text=f"Computer: {comp_choice}\nResult: {result}")

root = tk.Tk()
root.title("Rock Paper Scissor")

frame = tk.Frame(root)
frame.pack(pady=20)

tk.Label(frame, text="Choose One:", font=("Arial", 14)).pack()

btn_frame = tk.Frame(frame)
btn_frame.pack()

tk.Button(btn_frame, text="Rock", width=10, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Paper", width=10, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Scissor", width=10, command=lambda: play("Scissor")).grid(row=0, column=2, padx=5)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
