import tkinter as tk
from tkinter import messagebox, simpledialog

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flashcard Quiz App")
        self.root.geometry("500x400")
        self.root.config(bg="#f4f6f8")

        self.cards = [
            {"q": "Capital of India?", "a": "New Delhi"},
            {"q": "2 + 2 = ?", "a": "4"},
            {"q": "Python creator?", "a": "Guido van Rossum"},
        ]
        self.index = 0
        self.showing_answer = False

        self.counter = tk.Label(root, text="", bg="#f4f6f8", fg="#555", font=("Arial", 11))
        self.counter.pack(pady=(15, 5))

        self.card = tk.Label(root, text="", bg="white", fg="#222", font=("Arial", 16),
                             wraplength=400, width=40, height=7,
                             relief="groove", bd=2)
        self.card.pack(padx=20, pady=10)

        self.show_btn = tk.Button(root, text="Show Answer", width=18,
                                  command=self.toggle_answer)
        self.show_btn.pack(pady=5)

        nav = tk.Frame(root, bg="#f4f6f8")
        nav.pack(pady=5)

        tk.Button(nav, text="Previous", width=12, command=self.prev_card).grid(row=0, column=0, padx=5)
        tk.Button(nav, text="Next", width=12, command=self.next_card).grid(row=0, column=1, padx=5)
        tk.Button(nav, text="Add", width=12, command=self.add_card).grid(row=0, column=2, padx=5)

        manage = tk.Frame(root, bg="#f4f6f8")
        manage.pack(pady=5)

        tk.Button(manage, text="Edit", width=12, command=self.edit_card).grid(row=0, column=0, padx=5)
        tk.Button(manage, text="Delete", width=12, command=self.delete_card).grid(row=0, column=1, padx=5)

        self.refresh()

    def refresh(self):
        self.showing_answer = False
        self.show_btn.config(text="Show Answer")
        if not self.cards:
            self.card.config(text="No Flashcards. Click 'Add' to create one.")
            self.counter.config(text="Card 0 / 0")
            return
        self.card.config(text=self.cards[self.index]["q"])
        self.counter.config(text=f"Card {self.index + 1} / {len(self.cards)}")

    def toggle_answer(self):
        if not self.cards:
            return
        if self.showing_answer:
            self.card.config(text=self.cards[self.index]["q"])
            self.show_btn.config(text="Show Answer")
        else:
            self.card.config(text=self.cards[self.index]["a"])
            self.show_btn.config(text="Show Question")
        self.showing_answer = not self.showing_answer

    def next_card(self):
        if self.cards:
            self.index = (self.index + 1) % len(self.cards)
            self.refresh()

    def prev_card(self):
        if self.cards:
            self.index = (self.index - 1) % len(self.cards)
            self.refresh()

    def add_card(self):
        q = simpledialog.askstring("Add", "Question:", parent=self.root)
        if q is None:
            return
        a = simpledialog.askstring("Add", "Answer:", parent=self.root)
        if a is None:
            return
        self.cards.append({"q": q, "a": a})
        self.index = len(self.cards) - 1
        self.refresh()

    def edit_card(self):
        if not self.cards:
            return
        q = simpledialog.askstring("Edit", "Question:", initialvalue=self.cards[self.index]["q"], parent=self.root)
        if q is None:
            return
        a = simpledialog.askstring("Edit", "Answer:", initialvalue=self.cards[self.index]["a"], parent=self.root)
        if a is None:
            return
        self.cards[self.index] = {"q": q, "a": a}
        self.refresh()

    def delete_card(self):
        if not self.cards:
            return
        if messagebox.askyesno("Delete", "Delete this flashcard?"):
            del self.cards[self.index]
            self.index = max(0, min(self.index, len(self.cards) - 1))
            self.refresh()

if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()