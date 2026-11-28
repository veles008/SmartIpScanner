"""SmartIpScanner — точка входа приложения."""

import tkinter as tk
from tkinter import ttk
from tkinter import scrolledtext

import logic


def main():
    """Запускает главное окно приложения."""
    root = tk.Tk()
    root.title("SmartIpScanner")
    root.geometry("800x650")
    tk.Label(root, text="SmartIpScanner работает").pack(pady=20)

    """текстовое поле для выпвода результирующей информации"""

    log = scrolledtext.ScrolledText(root, wrap="word", state="disabled")
    log.pack(fill="both", expand=True, padx=5, pady=5)

    root.mainloop()


if __name__ == "__main__":
    main()
