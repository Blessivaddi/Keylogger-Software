
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

LOG_FILE = "keylog.txt"

def on_key(event):
    key = event.keysym
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {key}\n"

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

    refresh_log()

def refresh_log():
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        content = ""

    viewer.delete("1.0", tk.END)
    viewer.insert(tk.END, content)

root = tk.Tk()
root.title("Keyboard Event Logger (Educational)")
root.geometry("700x500")

label = tk.Label(root, text="Type inside this window. Only keys pressed in this app are logged.")
label.pack(pady=5)

entry = tk.Entry(root, width=60)
entry.pack(pady=10)
entry.bind("<Key>", on_key)

btn = tk.Button(root, text="Refresh Log", command=refresh_log)
btn.pack()

viewer = scrolledtext.ScrolledText(root, width=80, height=20)
viewer.pack(padx=10, pady=10, fill="both", expand=True)

refresh_log()
root.mainloop()
