import random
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
    instructions.pack(pady=(5, 10))

    status_row = tk.Frame(window)
    status_row.pack(pady=5)

    score = 0

    score_label = tk.Label(status_row, text="Score: 0", font=("Segoe UI", 12))
    score_label.pack(side="left", padx=20)

    timer_label = tk.Label(status_row, text="Time: 30 seconds", font=("Segoe UI", 12))
    timer_label.pack(side="left", padx=20)

    play_area = tk.Canvas(
        window,
        width=560,
        height=280,
        bg="white",
        highlightthickness=1,
        highlightbackground="gray",
    )
    play_area.pack(pady=10)

    target_size = 50

    target = play_area.create_oval(
        255,
        115,
        255 + target_size,
        115 + target_size,
        fill="red",
        outline="darkred",
        width=3,
    )

    def confirm_target_click(event):
        nonlocal score
        clicked_items = play_area.find_overlapping(
            event.x - 1,
            event.y - 1,
            event.x + 1,
            event.y + 1,
        )
        if target not in clicked_items:
            return

        score = score + 1
        score_label.config(text=f"Score: {score}")
        instructions.config(text="Target clicked!")
        max_target_x = 560 - target_size
        max_target_y = 280 - target_size
        target_x = random.randint(0, max_target_x)
        target_y = random.randint(0, max_target_y)
        play_area.coords(
            target,
            target_x,
            target_y,
            target_x + target_size,
            target_y + target_size,
        )

    play_area.tag_bind(target, "<Button-1>", confirm_target_click)

    window.mainloop()


if __name__ == "__main__":
    main()
