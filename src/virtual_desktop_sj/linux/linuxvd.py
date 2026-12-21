import os
import sys
import subprocess
import grp
import time
from src.configs import linux
from src.env.linux_env import *

# Configs for sway and sunshine
config = os.path.dirname(os.path.abspath(linux.__file__))
sway_conf = os.path.join(config, "virtual-desktop-sway-config")
sunshine_conf = os.path.join(config, "sunshine.conf")

class LinuxVirtualDesktop:
    def __init__(self, resolution: str, hz: str) -> None:
        self.resolution = resolution
        self.hz = hz
        self.swaypid = None
        self.sunshinepid = None

    # Starts sway and sunshine, and tracks their process ids
    def run(self):
        try:
            sway_process = subprocess.Popen(["sway", "-c", sway_conf], env=env)
            time.sleep(3)
            get_swaysock = subprocess.run(
                    "ls -t $XDG_RUNTIME_DIR/sway-ipc.1000.* | head -n 1",
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    shell=True
                    )
            swaysock = get_swaysock.stdout.strip()
            swaysock_split = swaysock.split(".")
            swaypid = swaysock_split[2]
            print(f"------------{swaysock}------------")
            
            sunshine_process = subprocess.run(["sunshine", sunshine_conf], env=env)

        finally:
            print("------Closing sway------")
            subprocess.run(["swaymsg", "-s", swaysock, "exit"])
            # Closes papersway leftover pipe
            subprocess.run(["rm", f"/run/user/1000/papersway.1000.{swaypid}.pipe"])
            dbus_process.terminate()

# Starts up a LinuxVirtualDesktop instance
def generate(resolution: str = "1920x1080", hz: str = "60") -> LinuxVirtualDesktop:
    return LinuxVirtualDesktop(resolution, hz)
