import tkinter as tk
from tkinter import messagebox


class MiniApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("My Python GUI App")
        self.root.geometry("360x220")
        self.root.resizable(False, False)

        self.clicks = 0

        title = tk.Label(root, text="Мини-приложение на Tkinter", font=("Arial", 12, "bold"))
        title.pack(pady=(14, 8))

        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=6)
        self.entry.insert(0, "Введите ваше имя")

        hello_btn = tk.Button(root, text="Поприветствовать", command=self.say_hello, width=22)
        hello_btn.pack(pady=6)

        self.counter_label = tk.Label(root, text="Нажатий: 0", font=("Arial", 10))
        self.counter_label.pack(pady=6)

        click_btn = tk.Button(root, text="Нажми меня", command=self.count_click, width=22)
        click_btn.pack(pady=6)

    def say_hello(self) -> None:
        name = self.entry.get().strip()
        if not name:
            name = "гость"
        messagebox.showinfo("Привет", f"Здравствуйте, {name}!")

    def count_click(self) -> None:
        self.clicks += 1
        self.counter_label.config(text=f"Нажатий: {self.clicks}")


if __name__ == "__main__":
    root = tk.Tk()
    app = MiniApp(root)
    root.mainloop()
