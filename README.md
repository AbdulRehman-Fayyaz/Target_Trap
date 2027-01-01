# Target Trap

Target Trap is a simple Windows game built with Python and Tkinter.
The player clicks a moving target during a 30-second round to earn points.

The project currently opens a basic window. It does not contain gameplay code
yet.

## Development setup

The project was checked with Python 3.14.7. In PowerShell, go to the
project folder and create the virtual environment once:

```powershell
py --version
py -m venv .venv
```

Activate it when you work on the project, and leave it when you are done:

```powershell
.\.venv\Scripts\Activate.ps1
# Work on the project with the environment active.
deactivate
```

The virtual environment keeps project tools separate from other Python
projects. It is stored in `.venv`, which Git ignores.

## Python requirements

The current project needs Python with Tkinter and `sqlite3`. Both are
available in the checked Python 3.14.7 environment:

- Tkinter: Tk 9.0
- `sqlite3`: SQLite 3.50.4

These modules are included with Python, so no additional Python packages
are currently required. Check them from the project folder with:

```powershell
.\.venv\Scripts\python.exe -c "import sqlite3, tkinter; print('Tk:', tkinter.TkVersion); print('SQLite:', sqlite3.sqlite_version)"
```

## Run the application

From the project folder, run:

```powershell
.\.venv\Scripts\python.exe main.py
```

The script opens a Tkinter window. `tk.Tk()` creates the window,
`window.title("Target Trap")` sets its title, `window.geometry("640x480")` sets
its initial size, `window.minsize(480, 360)` sets its minimum size, and
`tk.Label(...)` adds visible text, `heading.pack(pady=20)` places it in the
window with 20 pixels of padding above and below. The instructions label gives
a short description of the planned 30-second game. The score and timer labels
are grouped in a `tk.Frame` status row so they are easier to read. The score
label displays `Score: 0`, and the timer label displays `Time: 30 seconds`
without counting down yet. `tk.Canvas(...)` creates a visible play area for
future target drawing. `create_oval(255, 115, 305, 165, ...)` draws a red oval
target using two opposite corner coordinates: the top-left is `(255, 115)` and
the bottom-right is `(305, 165)`. The `score` variable starts at `0` and represents
the current score in the program. The target uses `tag_bind` to detect a left
mouse click and call `confirm_target_click`, which changes the instructions
text to `Target clicked!`. A successful target click then adds exactly `1`
to `score` and updates the score label. The handler also checks overlapping
canvas items at the click position, so a click elsewhere does not change the
score. After a successful click, `random.randint()` selects a random top-left
position and `coords` moves the 50-pixel target while keeping it inside the
560×280 canvas. The code reads the actual canvas size and clamps the target
size and maximum coordinates. It uses `0` as a safe maximum if the available
canvas dimension is smaller than the target.
`window.mainloop()` keeps the window open and handles events such as closing it.
The `if __name__ == "__main__":` guard calls `main()` only when this file is
run directly, not when another Python file imports it.

## Manual repeated-click check

1. Start the application from the project folder.
2. Confirm that the score begins at `0`.
3. Click only the red target five times.
4. Confirm that the score becomes `5` and the target moves after each click.
5. Click a few white areas outside the target.
6. Confirm that outside clicks do not increase the score or move the target.
7. Close the window and run the application again.

## Target click developer note

When the player left-clicks the target canvas item, Tkinter calls
`confirm_target_click`. The handler first finds canvas items near the click.
If the target is not among them, it stops without changing anything. Otherwise,
it increases `score`, updates `score_label`, confirms the click in the
instructions, and moves the target to a random position that fits the canvas.

## Start Game button

The window now includes a visible `Start Game` button. Its status label begins
with `Ready. Press Start Game to begin.` and changes to `Game started.` when
the button is pressed. The round is not timed or active yet; later steps will
add game state and the 30-second countdown.

The `game_active` variable explicitly represents whether a round is running.
It begins with `False` at startup and is changed to `True` when `Start Game`
is pressed. The actual target-scoring guard and round ending will use this
state in later steps.

## Active-round scoring guard

Target clicks now check `game_active` before overlap detection or scoring. When
the value is `False`, the click is ignored. When `Start Game` sets it to
`True`, target clicks can increase the score and move the target.

## New-round score reset

Pressing `Start Game` sets `score` back to `0` and updates the score label to
`Score: 0`. This makes every new round begin with a clean score, while the
timer and database features will be added in later steps.

## Prevent restarting an active round

The Start Game handler checks `game_active` before resetting the score or
changing the status. If a round is already active, it returns without starting
another round. The button may therefore be pressed, but it will not create
a second active round or erase the current score.

## Tkinter scheduling and elapsed time

Tkinter uses an event loop that repeatedly handles button clicks, mouse clicks,
label updates, and window events. A countdown should not use a long-running
`time.sleep()` loop because that loop blocks the event loop and freezes the
window. Instead, a future round will record a reliable start time and schedule
short callback checks with `window.after(milliseconds, function)`.

Tkinter’s `after` method is useful because it does not block the window; it
asks the event loop to call a function again later. The game will compare
elapsed time with the start time instead of subtracting one imagined second per
callback, because callbacks can occasionally arrive late.

## Round start time

Starting a round now records `round_start_time` with `time.monotonic()`. This
clock is suitable for elapsed-time measurement because it is intended to move
forward consistently without depending on the wall-clock date or time. The
timer display will be updated in a later step.

## Countdown update

Starting a round now schedules `update_timer()` with `window.after(100, ...)`.
The callback calculates elapsed time with the stored monotonic start time and
updates the timer label to the remaining whole seconds. It schedules itself
again until the displayed remaining time reaches zero. The callback does not
freeze the window.

## Round timeout

When elapsed monotonic time reaches 30 seconds, `update_timer()` sets
`game_active` to `False`, stops scheduling callbacks, shows `Time: 0 seconds`,
and displays the final score in the status label. Target clicks are ignored
after the deadline because scoring requires `game_active` to be `True`.

## Git workflow

Git records snapshots of your project's changes. For each meaningful change,
check `git status`, stage the intended files with `git add`, and review the
staged changes with `git diff --cached`. Then use `git commit` to save a
snapshot locally. If you choose to share it, use `git push` to send it to the
configured remote repository.

Do not commit passwords, tokens, virtual environments, local databases, caches,
or generated build output.

## Roadmap

1. Create the game window.
2. Add target-clicking gameplay and 30-second rounds.
3. Save scores in a local database and display score history.
4. Add tests and documentation.
5. Build a portable Windows executable.
6. Prepare GitHub releases and preserve scores during updates.
