# Target Trap

Target Trap is a simple Windows game built with Python and Tkinter.
The player clicks a moving target during a 30-second round to earn points.

This project is at the initial setup stage. The current version does not
contain gameplay code yet.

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

## Run the welcome script

From the project folder, run:

```powershell
.\.venv\Scripts\python.exe main.py
```

The script currently prints a welcome message in the PowerShell window.
The message is inside a function named `main`. A function groups instructions
under a name so they can be called together. `main()` calls that function;
the parentheses are where arguments could go, but this function needs none.
The `if __name__ == "__main__":` guard calls `main()` only when this file is
run directly. If another Python file imports it, the welcome message is not
printed automatically.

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
