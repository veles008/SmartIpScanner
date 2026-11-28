"""SmartIpScanner — точка входа приложения."""

import tkinter as tk


def main() -> None:
    """Запускает главное окно приложения."""
    root = tk.Tk()
    root.title("SmartIpScanner")
    root.geometry("400x300")

    tk.Label(root, text="SmartIpScanner работает").pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main()
