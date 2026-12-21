import platform
from src.virtual_desktop_sj.linux import linuxvd

os = platform.system()

def main():
    if os == "Linux":
        vd = linuxvd.generate()
        vd.run()

if __name__ == "__main__":
    main()
