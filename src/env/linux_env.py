import os
import subprocess

# Section initializes default environment variables for sway and sunshine setup
env = {
"XDG_SESSION_TYPE":"wayland",
"XDG_CURRENT_DESKTOP":"sway",
"XDG_RUNTIME_DIR": os.environ.get("XDG_RUNTIME_DIR"),
"XDG_CONFIG_HOME": f"{os.environ.get("HOME")}/.config",
"LIBSEAT_BACKEND": "noop",
# Initializes a headless output - virtual monitor
# CRITICAL: Force libinput to actively monitor inputs alongside the headless engine
"WLR_BACKENDS": "headless,libinput",
# "WLR_LIBINPUT_NO_DEVICES": "1",
# Use an integer to specify number of headless monitors
"WLR_HEADLESS_OUTPUTS": "1",
# Get wlroots to setup a seperate seat from seat0
# "WLR_SEAT": "sunshine-seat",
"WLR_DRM_DEVICES": "/dev/dri/renderD128",
}

# Section initializes dynamic environment variables for sway and sunshine setup

# Creates dbus session bus and passes the location into sway and sunshine
dbus_process = subprocess.Popen(
        ["dbus-daemon", "--session", "--print-address", "--no-fork"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
        )
# Tell the type checker stdout definitely exists
assert dbus_process.stdout is not None
dbus_address = dbus_process.stdout.readline().strip()

env["DBUS_SESSION_BUS_ADDRESS"] = dbus_address

# Sets WAYLAND_DISPLAY variable
# Checks to see if a wayland display is already running or not, and names the variable accordingly
get_wayland = subprocess.run(
        "basename $(ls -t $XDG_RUNTIME_DIR/wayland-* | head -n 1)",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        shell=True
        )
wayland_display = get_wayland.stdout.strip()
if len(wayland_display) > 0:
    name, number = wayland_display.split("-")
    wayland_display = f"{name}-{str(int(number) + 1 )}"
else:
    wayland_display = "wayland-1"

# Tells sunshine to target certain wayland display
env["WAYLAND_DISPLAY"] = wayland_display
