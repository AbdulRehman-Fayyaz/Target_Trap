import tkinter as tk


def main():
    window = tk.Tk()
    window.title("Target Trap")
    window.geometry("640x480")
    window.minsize(480, 360)

    heading = tk.Label(window, text="Target Trap", font=("Segoe UI", 24, "bold"))
    heading.pack(pady=20)

    instructions = tk.Label(
        window,
        text="Click the target to score points during the 30-second round.",
    )
    instructions.pack(pady=10)

    score_label = tk.Label(window, text="Score: 0")
    score_label.pack(pady=10)

    timer_label = tk.Label(window, text="Time: 30 seconds")
    timer_label.pack(pady=10)

    play_area = tk.Canvas(
        window,
        width=560,
        height=280,
        bg="white",
        highlightthickness=1,
        highlightbackground="gray",
    )
    play_area.pack(pady=10)

    target = play_area.create_oval(
        255,
        115,
        305,
        165,
        fill="red",
        outline="darkred",
        width=3,
    )

    window.mainloop()


if __name__ == "__main__":
    main()
