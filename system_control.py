import pyautogui
import psutil
import ctypes
from pathlib import Path
from datetime import datetime

def system_status():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent
    battery = psutil.sensors_battery()

    battery_status = (
        f"{battery.percent}%"
        if battery else "Not available"
    )

    return (
        f"CPU usage: {cpu}%\n"
        f"RAM usage: {ram}%\n"
        f"Disk usage: {disk}%\n"
        f"Battery: {battery_status}"
    )

def take_screenshot():
    folder = Path(__file__).parent / "screenshots"
    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = folder / f"screenshot_{timestamp}.png"

    pyautogui.screenshot().save(str(filename))
    return f"Screenshot saved to {filename}"

def volume_up():
    pyautogui.press("volumeup", presses=5)
    return "Volume increased."

def volume_down():
    pyautogui.press("volumedown", presses=5)
    return "Volume decreased."

def mute_volume():
    pyautogui.press("volumemute")
    return "Mute toggled."

def lock_computer():
    ctypes.windll.user32.LockWorkStation()
    return "Computer lock requested."

if __name__ == "__main__":
    print(system_status())
