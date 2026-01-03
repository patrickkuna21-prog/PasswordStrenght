import tkinter as tk
def check_strenght():
    password = entry.get()
    lenght = len(password)
    if lenght <= 5:
        result_label.config(text="Weak", fg="red")
    elif 6 <= lenght <= 8:
        result_label.config(text="Medium", fg="yellow")
    elif 9 <= lenght <= 12:
        result_label.config(text="Strong", fg="green")
    else:
        result_label.config(text="Very Strong", fg="blue")
root = tk.Tk()
root.title("Lenght Converter App")
root.geometry("400x400")
title_label = tk.Label(root, text="Password Checker", font=("Arial", 16))
title_label.pack(pady=20)
entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=10)
check_button = tk.Button(root, text="Check", command=check_strenght)
check_button.pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)
root.mainloop()