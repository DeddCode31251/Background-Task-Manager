l"""
Background Task Manager
Made by Deadcode

https://github.com/DeddCode31251/Background-Task-Manager/
"""
import os
import subprocess
import signal
import tkinter as tk

from tkinter import ttk,filedialog,messagebox

tasks = {}

def new_task(name, path,ex='python3'):
    """ Add new Task """
    
    if not os.path.isfile(path):
        messagebox.showerror("Error", "File not found!")
        return
    if name in tasks and tasks[name].poll() is None:
        messagebox.showerror("Error", "Task already exists!")
        return
    
    try:
        process = subprocess.Popen(
            [ex, path],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )

        tasks[name] = process
        refresh_tasks()

        messagebox.showinfo(
            "Success",
            f"{name} started successfully!\nPID: {process.pid}"
        )

    except Exception as err:
        messagebox.showerror("Error", str(err))

def close_task(name):
    """ Close a task """
    process = tasks.get(name)

    if process is None:
        return
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=3)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()
    except ProcessLookupError:
        pass
    refresh_tasks()

    
def run_background():
    """ Run task in the background """
    name = name_entry.get().strip()
    path = path_entry.get().strip()
    ex = interpreter_entry.get().strip() or "python3"

    if not name or not path:
        messagebox.showwarning(
            "Warning",
            "Please enter a task name and script path."
        )
        return
    
    new_task(name, path, ex)
    
    
# GUI Functions

def browse_file():
    """Open file picker."""
    path = filedialog.askopenfilename(
        title="Select a script",
        filetypes= [
            ("Python files", "*.py"),
            ("Shell scripts", "*.sh"),
            ("All files", "*.*")
        ]
    )

    if path:
        path_entry.delete(0, tk.END)
        path_entry.insert(0, path)

def stop_selected():
    """ Stop the selected task """

    selected = task_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a task first"
        )

        return

    name = task_table.item(selected[0], "values")[0]
    close_task(name)

def refresh_tasks():
    """ Refresh task information """
    for item in task_table.get_children():
        task_table.delete(item)
    for name, process in tasks.items():
        status = (
            "Running"
            if process.poll() is None
            else "Stopped"
        )

        task_table.insert(
            "",
            tk.END,
            values=(name, process.pid, status)
        )

def auto_refresh():
    """ Automatically refresh the task list"""
    refresh_tasks()
    root.after(1000, auto_refresh)
def ui():
    pass


# Main loop

def main():
    ui()
if __name__ = __main__:
    main()
