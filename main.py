import tkinter as tk


def main():
    window = tk.Tk()
    window.title("Target Trap")
    window.geometry("640x480")
    window.minsize(480, 360)

    heading = tk.Label(window, text="Target Trap", font=("Segoe UI", 24, "bold"))
    heading.pack(pady=20)

    window.mainloop()


if __name__ == "__main__":
    main()
