import json
import tkinter as tk
from tkinter import messagebox, ttk
from urllib.request import urlopen

API_URL = "http://localhost:3000/events"


def load_events():
    try:
        with urlopen(API_URL, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception as exc:
        messagebox.showerror("Ошибка подключения", f"Не удалось загрузить данные:\n{exc}")
        return

    for row in tree.get_children():
        tree.delete(row)

    for item in data.get("items", []):
        tree.insert(
            "",
            tk.END,
            values=(
                item.get("title"),
                item.get("subject"),
                item.get("type"),
                item.get("dueAt"),
                item.get("status"),
            ),
        )


root = tk.Tk()
root.title("Дедлайны колледжа — Events Client")
root.geometry("760x380")
root.configure(bg="#f5f6fa")

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=28, font=("Segoe UI", 10), background="#ffffff", fieldbackground="#ffffff")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#e1e4e8")

header = tk.Label(root, text="Учебные задания и дедлайны", font=("Segoe UI", 13, "bold"), bg="#f5f6fa", fg="#2f3640")
header.pack(pady=(12, 8))

columns = ("title", "subject", "type", "dueAt", "status")
tree = ttk.Treeview(root, columns=columns, show="headings", height=9)

tree.heading("title", text="Заголовок")
tree.heading("subject", text="Дисциплина")
tree.heading("type", text="Тип")
tree.heading("dueAt", text="Срок сдачи")
tree.heading("status", text="Статус")

tree.column("title", width=180)
tree.column("subject", width=210)
tree.column("type", width=70, anchor="center")
tree.column("dueAt", width=110, anchor="center")
tree.column("status", width=90, anchor="center")

tree.pack(padx=16, pady=4, fill=tk.BOTH, expand=True)

refresh_btn = tk.Button(
    root,
    text="Обновить список",
    command=load_events,
    font=("Segoe UI", 10, "bold"),
    bg="#2f80ed",
    fg="white",
    relief="flat",
    padx=16,
    pady=6,
    cursor="hand2",
)
refresh_btn.pack(pady=12)

load_events()
root.mainloop()
