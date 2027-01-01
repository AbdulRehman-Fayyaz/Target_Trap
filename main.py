import random
import time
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

    status_label = tk.Label(
        window,
        text="Ready. Press Start Game to begin.",
        font=("Segoe UI", 11),
    )
    status_label.pack(pady=(5, 10))

    game_active = False
    score = 0
    round_start_time = None

    status_row = tk.Frame(window)
    status_row.pack(pady=5)

    score_label = tk.Label(status_row, text="Score: 0", font=("Segoe UI", 12))
    score_label.pack(side="left", padx=20)

    timer_label = tk.Label(status_row, text="Time: 30 seconds", font=("Segoe UI", 12))
    timer_label.pack(side="left", padx=20)

    def update_timer():
        nonlocal game_active
        if not game_active:
            return

        elapsed_seconds = time.monotonic() - round_start_time
        remaining_seconds = max(0, 30 - int(elapsed_seconds))
        timer_label.config(text=f"Time: {remaining_seconds} seconds")

        if elapsed_seconds >= 30:
            game_active = False
            status_label.config(text=f"Round finished! Final score: {score}")
            timer_label.config(text="Time: 0 seconds")
            return

        window.after(100, update_timer)

    def start_game():
        nonlocal game_active, score, round_start_time
        if game_active:
            return

        score = 0
        score_label.config(text="Score: 0")
        round_start_time = time.monotonic()
        game_active = True
        status_label.config(text="Game started.")
        update_timer()

    start_button = tk.Button(
        window,
        text="Start Game",
        command=start_game,
        width=15,
    )
    start_button.pack(pady=5)

    play_area_width = 560
    play_area_height = 280
    target_size = 50

    play_area = tk.Canvas(
        window,
        width=play_area_width,
        height=play_area_height,
        bg="white",
        highlightthickness=1,
        highlightbackground="gray",
    )
    play_area.pack(pady=10)

    target_width = min(target_size, play_area_width)
    target_height = min(target_size, play_area_height)
    initial_target_x = max(0, (play_area_width - target_width) // 2)
    initial_target_y = max(0, (play_area_height - target_height) // 2)

    target = play_area.create_oval(
        initial_target_x,
        initial_target_y,
        initial_target_x + target_width,
        initial_target_y + target_height,
        fill="red",
        outline="darkred",
        width=3,
    )

    def confirm_target_click(event):
        nonlocal score, game_active
        if not game_active:
            return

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

        current_width = max(0, play_area.winfo_width())
        current_height = max(0, play_area.winfo_height())
        target_width = min(target_size, current_width)
        target_height = min(target_size, current_height)
        max_target_x = max(0, current_width - target_width)
        max_target_y = max(0, current_height - target_height)
        target_x = random.randint(0, max_target_x)
        target_y = random.randint(0, max_target_y)
        play_area.coords(
            target,
            target_x,
            target_y,
            target_x + target_width,
            target_y + target_height,
        )

    play_area.tag_bind(target, "<Button-1>", confirm_target_click)

    window.mainloop()


if __name__ == "__main__":
    main()
