import tkinter as tk
import random

quotes = [
    ("Believe in yourself and all that you are.", "Christian D. Larson"),
    ("Never give up on your dreams.", "Nelson Mandela"),
    ("Success is the sum of small efforts.", "Robert Collier"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Do what you can with what you have.", "Theodore Roosevelt"),
    ("Every day is a new beginning.", "Unknown"),
    ("Stay positive and work hard.", "Unknown"),
    ("Learning never exhausts the mind.", "Leonardo da Vinci")
]

previous_quote = None

def new_quote():
    global previous_quote
    available_quotes = [q for q in quotes if q != previous_quote]
    selected_quote = random.choice(available_quotes)
    previous_quote = selected_quote
    quote_text, author = selected_quote
    quote_label.config(text='"' + quote_text + '"')
    author_label.config(text="- " + author)

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("550x350")
root.configure(bg="#E8EAF6")

heading = tk.Label(
    root,
    text="Random Quote Generator",
    font=("Arial", 22, "bold"),
    bg="#E8EAF6",
    fg="#283593"
)
heading.pack(pady=25)

quote_label = tk.Label(
    root,
    text="",
    font=("Arial", 15, "italic"),
    bg="#E8EAF6",
    fg="#333333",
    wraplength=450,
    justify="center"
)
quote_label.pack(pady=25)

author_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#E8EAF6",
    fg="#555555"
)
author_label.pack(pady=10)

button = tk.Button(
    root,
    text="New Quote",
    font=("Arial", 13, "bold"),
    bg="#3949AB",
    fg="white",
    padx=25,
    pady=10,
    command=new_quote
)
button.pack(pady=25)

new_quote()
root.mainloop()