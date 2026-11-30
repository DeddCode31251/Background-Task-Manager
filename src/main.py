"""
Background Task Manager
Made by Deadcode

https://github.com/DeddCode31251/Background-Task-Manager/
"""

import os
import signal
import subprocess
import tkinter as tk

from tkinter import ttk, filedialog, messagebox



# Global Variables

tasks = {}

root = None
task_table = None
name_entry = None
path_entry = None
interpreter_entry = None

# Task Management
def new_task(name, path, ex="python3"):
    """Start a new task in the background."""

    if not os.path.isfile(path):
        messagebox.showerror(
            "Error",
            "File not found!",
            parent=root
        )
        return

    if name in tasks and tasks[name].poll() is None:
        messagebox.showerror(
            "Error",
            "Task already exists!",
            parent=root
        )
        return

    try:
        process = subprocess.Popen(
            [ex, path],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True
        )

        tasks[name] = process

        refresh_tasks()

        messagebox.showinfo(
            "Success",
            f"{name} started successfully!\nPID: {process.pid}",
            parent=root
        )

    except Exception as err:
        messagebox.showerror(
            "Error",
            str(err),
            parent=root
        )


def close_task(name):
    """Stop a background task."""

    process = tasks.get(name)

    if process is None:
        return

    if process.poll() is not None:
        refresh_tasks()
        return

    try:
        os.killpg(process.pid, signal.SIGTERM)

        try:
            process.wait(timeout=3)

        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()

    except ProcessLookupError:
        pass

    refresh_tasks()


def run_background():
    """Get task information and start it."""

    name = name_entry.get().strip()
    path = path_entry.get().strip()
    ex = interpreter_entry.get().strip() or "python3"

    if not name or not path:
        messagebox.showwarning(
            "Warning",
            "Please enter a task name and script path.",
            parent=root
        )
        return

    new_task(name, path, ex)

# GUI Functions
def browse_file():
    """Open a file picker."""

    path = filedialog.askopenfilename(
        parent=root,
        title="Select a script",
        filetypes=[
            ("Python files", "*.py"),
            ("Shell scripts", "*.sh"),
            ("All files", "*.*")
        ]
    )

    if path:
        path_entry.delete(0, tk.END)
        path_entry.insert(0, path)


def stop_selected():
    """Stop the selected task."""

    selected = task_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a task first.",
            parent=root
        )
        return

    values = task_table.item(selected[0], "values")

    if not values:
        return

    name = values[0]

    confirm = messagebox.askyesno(
        "Confirm",
        f"Are you sure you want to stop {name}?",
        parent=root
    )

    if confirm:
        close_task(name)


def refresh_tasks():
    """Refresh the task table without unnecessary rebuilding."""

    existing_items = {}

    for item in task_table.get_children():
        values = task_table.item(item, "values")

        if values:
            existing_items[values[0]] = item

    for name, process in tasks.items():

        status = (
            "Running"
            if process.poll() is None
            else "Stopped"
        )

        values = (name, process.pid, status)

        if name in existing_items:
            task_table.item(
                existing_items[name],
                values=values
            )

        else:
            task_table.insert(
                "",
                tk.END,
                iid=name,
                values=values
            )


def auto_refresh():
    """Automatically refresh task statuses."""

    if not root.winfo_exists():
        return

    refresh_tasks()

    root.after(1000, auto_refresh)



# GUI Layout


def ui():

    global root
    global name_entry
    global path_entry
    global interpreter_entry
    global task_table

    root = tk.Tk()

    root.title("Background Task Manager | Deadcode")
    root.geometry("800x550")
    root.minsize(650, 450)

    # Main container
    main_frame = ttk.Frame(root, padding=20)
    main_frame.pack(fill="both", expand=True)

    # Title
    title = ttk.Label(
        main_frame,
        text="Background Task Manager",
        font=("Arial", 20, "bold")
    )

    title.pack(pady=(0, 20))

    
    # Input Frame
    

    input_frame = ttk.LabelFrame(
        main_frame,
        text="New Task",
        padding=15
    )

    input_frame.pack(fill="x", pady=5)

    # Task Name
    ttk.Label(
        input_frame,
        text="Task Name"
    ).grid(row=0, column=0, sticky="w", pady=5)

    name_entry = ttk.Entry(
        input_frame,
        width=40
    )

    name_entry.grid(
        row=0,
        column=1,
        padx=10,
        pady=5
    )

    # Script Path
    ttk.Label(
        input_frame,
        text="Script Path"
    ).grid(row=1, column=0, sticky="w", pady=5)

    path_entry = ttk.Entry(
        input_frame,
        width=40
    )

    path_entry.grid(
        row=1,
        column=1,
        padx=10,
        pady=5
    )

    browse_button = ttk.Button(
        input_frame,
        text="Browse",
        command=browse_file
    )

    browse_button.grid(
        row=1,
        column=2,
        padx=5
    )

    # Interpreter
    ttk.Label(
        input_frame,
        text="Interpreter"
    ).grid(row=2, column=0, sticky="w", pady=5)
    interpreter_entry = ttk.Entry(
        input_frame,
        width=40
    )
    interpreter_entry.insert(0, "python3")
    interpreter_entry.grid(
        row=2,
        column=1,
        padx=10,
        pady=5
    )

    
    # Buttons
    button_frame = ttk.Frame(main_frame)

    button_frame.pack(
        fill="x",
        pady=15
    )

    ttk.Button(
        button_frame,
        text="Start Task",
        command=run_background
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Stop Selected",
        command=stop_selected
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Refresh",
        command=refresh_tasks
    ).pack(side="left", padx=5)

    
    # Task Table
    

    table_frame = ttk.LabelFrame(
        main_frame,
        text="Running Tasks",
        padding=10
    )

    table_frame.pack(
        fill="both",
        expand=True
    )

    columns = ("name", "pid", "status")

    task_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        selectmode="browse"
    )

    task_table.heading(
        "name",
        text="Task Name"
    )

    task_table.heading(
        "pid",
        text="PID"
    )

    task_table.heading(
        "status",
        text="Status"
)
    task_table.column(
        "name",
        width=300,
        anchor="w"
    )

    task_table.column(
        "pid",
        width=120,
        anchor="center"
    )

    task_table.column(
        "status",
        width=150,
        anchor="center"
    )

    # Scrollbar
    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=task_table.yview
    )

    task_table.configure(

        yscrollcommand=scrollbar.set
    )
    task_table.pack(
        side="left",
        fill="both",
        expand=True
    )
    scrollbar.pack(
        side="right",
        fill="y"
    )
    # Automatic refresh
    auto_refresh()

    root.mainloop()

# Main
def main():
    ui()

if __name__ == "__main__":
    main()
