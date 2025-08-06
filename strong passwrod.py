from tkinter import *

def check_strength():
    pwd = entry.get()
    length = len(pwd)
    if length == 0:
        result.set("Enter a password")
    elif length < 6:
        result.set("Weak password")
    elif length < 10:
        result.set("Medium password")
    else:
        result.set("Strong password")

root = Tk()
root.title("Password Strength Checker")

Label(root, text="Enter Password:").grid(row=0, column=0, padx=10, pady=10)
entry = Entry(root, show='*', width=30)
entry.grid(row=0, column=1, padx=10, pady=10)

result = StringVar()
Label(root, textvariable=result).grid(row=1, column=0, columnspan=2, pady=10)

Button(root, text="Check Strength", command=check_strength).grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
