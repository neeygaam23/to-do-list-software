# Everyday Todo List

A lightweight PyQt6 desktop todo overlay for Windows. It keeps today's tasks visible in a slim always-on-top bar, stores tasks in a local SQLite database, and supports system tray controls for restoring or exiting the app.

## Features

- Always-on-top translucent overlay at the top of the screen
- Add tasks for the current day
- Mark tasks complete by clicking them
- Delete tasks with right-click
- Minimize to the system tray
- Local SQLite storage, no external backend required
- First-launch prompt when there are no tasks for today

## Project Structure

- `main.py` starts the Qt application and initializes the database
- `overlay_window.py` defines the overlay UI and task actions
- `task_db.py` handles SQLite persistence in `data/tasks.db`
- `tray_icon.py` adds the system tray menu and restore/exit actions
- `start_todo.bat` launches the app from a Windows shell
- `TodoOverlay.spec` is the PyInstaller build spec

## Requirements

- Python 3.10+ recommended
- PyQt6

The repository does not currently include a `requirements.txt`, so install the app dependency manually:

```bash
pip install PyQt6
```

## Run

From the project root:

```bash
python main.py
```

On Windows, you can also use:

```bat
start_todo.bat
```

## How It Works

When the app starts, it creates the SQLite database file at `data/tasks.db` if needed, then loads tasks for today into the overlay. Tasks are stored with the date they were created, so the view is focused on the current day by default.

- Click `+` to add a new task
- Click a task to toggle completed state
- Right-click a task to delete it
- Click `_` to hide the overlay to the system tray
- Use the tray menu to show the overlay again or exit the app

## Packaging

A PyInstaller spec file is included as `TodoOverlay.spec`. If you want to create a standalone executable, build from that spec with PyInstaller after installing it in your environment.

## Data Storage

Task data is stored locally under:

```text
data/tasks.db
```

Delete that file if you want to reset the app's task history.

## Notes

- The app uses a default system theme icon for the tray, so you may want to replace it with a custom `.ico` file later.
- If you plan to distribute the app, bundle PyQt6 and the generated database folder as needed by your packaging workflow.
