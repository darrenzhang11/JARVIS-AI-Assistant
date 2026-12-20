import webbrowser
import subprocess

WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "linkedin": "https://www.linkedin.com",
    "github": "https://www.github.com",
    "gmail": "https://mail.google.com",
    "spotify": "https://open.spotify.com",
    "chatgpt": "https://chatgpt.com",
    "elc": "https://uga.view.usg.edu",
    "espn": "https://www.espn.com"
}

APPLICATIONS = {
    "calculator": "calc.exe",
    "notepad": "notepad.exe",
    "file explorer": "explorer.exe",
    "excel": "excel.exe",
    "word": "winword.exe",
    "powerpoint": "powerpnt.exe"
}

def open_application(name):
    name = name.lower().strip()

    try:
        if name in WEBSITES:
            webbrowser.open(WEBSITES[name])
            return f"Opening {name}."

        if name in APPLICATIONS:
            subprocess.Popen([APPLICATIONS[name]])
            return f"Opening {name}."

        return f"{name} is not currently supported."

    except Exception as e:
        return f"Unable to open {name}: {e}"


if __name__ == "__main__":
    name = input("What would you like to open? ")
    print(open_application(name))
