import subprocess

# This module contains shortcuts for runing scripts through a specific interpreter

def bash_interpreter(script: str):
    return subprocess.Popen(["bash", script])
