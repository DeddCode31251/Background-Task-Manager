"""
Background Task Manager
Made by Deadcode

https://github.com/DeddCode31251/Background-Task-Manager/
"""
import os
import subprocess

tasks = {}

def new_task(name, path,ex='python3'):
    """ Add new Task """
    if not os.path.isfile(path):
        return print(f"[!!]: Error File not found")
        
    process = subprocess.Popen(
        [ex, path],
        stdout=subprocess.DEVNULL
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )

    tasks[name] = process
    print(f"[!!]: {name} is working in the background")

def close_task():
    """ Close a task """
    process = tasks.get(name)

    if process is None:
        print("[!!]: Error task not found")

    if process.poll() is not None:
        print("[!!] Task is already stopped")
        return
    process.terminate()
    process.wait()

    print(f"[!!]: {name} stopped successfully")
    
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
