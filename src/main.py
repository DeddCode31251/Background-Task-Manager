"""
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
            stdout=subprocess.DEVNULL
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

    
def run_background(name, path, ex="python3"):
    """ Run task in the background """
    try:
        process = subprocess.Popen(
            [ex, path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            start_new_session=True
        )

        tasks[name] = process

        print(f"[!!]: Success, {name} started in background")
        print(f"[PID]: {process.pid}")

        return process
    except Exception as err:
        print(f"[!!]: Could not start task: {err}")
        return None
    

def ui():
    pass
    
def main():
    pass
if __name__ = __main__:
    main()
