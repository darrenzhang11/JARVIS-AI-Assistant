import customtkinter as ctk
import tkinter as tk
import subprocess
import threading
import queue
import psutil
import math
import sys
from pathlib import Path

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#050D17"
PANEL = "#0B1929"
CYAN = "#00D9FF"
WHITE = "#E0F7FF"
PROJECT = Path(__file__).resolve().parent


class JarvisGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("J.A.R.V.I.S. Intelligence System")
        self.geometry("1050x850")
        self.minsize(800, 750)
        self.configure(fg_color=BG)

        self.process = None
        self.messages = queue.Queue()
        self.angle = 0

        # Header
        ctk.CTkLabel(
            self,
            text="J.A.R.V.I.S.",
            font=("Consolas", 42, "bold"),
            text_color=CYAN
        ).pack(pady=(20, 0))

        ctk.CTkLabel(
            self,
            text="PERSONAL ARTIFICIAL INTELLIGENCE SYSTEM",
            font=("Consolas", 13),
            text_color=WHITE
        ).pack()

        self.status = ctk.CTkLabel(
            self,
            text="SYSTEM STANDBY",
            font=("Consolas", 16),
            text_color=CYAN
        )
        self.status.pack(pady=10)

        # Animated reactor
        self.canvas = tk.Canvas(
            self,
            width=300,
            height=300,
            bg=BG,
            highlightthickness=0
        )
        self.canvas.pack()

        # System metrics
        metrics = ctk.CTkFrame(self, fg_color=PANEL)
        metrics.pack(fill="x", padx=30, pady=10)

        self.metric_labels = {}

        for name in ["CPU", "RAM", "DISK", "BATTERY"]:
            frame = ctk.CTkFrame(metrics, fg_color=BG)
            frame.pack(
                side="left", expand=True,
                fill="both", padx=6, pady=10
            )

            ctk.CTkLabel(
                frame,
                text=name,
                font=("Consolas", 13),
                text_color=CYAN
            ).pack(pady=(8, 0))

            label = ctk.CTkLabel(
                frame,
                text="--%",
                font=("Consolas", 26, "bold"),
                text_color=WHITE
            )
            label.pack(pady=8)
            self.metric_labels[name] = label

        # Conversation log
        ctk.CTkLabel(
            self,
            text="LIVE CONVERSATION LOG",
            font=("Consolas", 14, "bold"),
            text_color=CYAN
        ).pack(pady=(10, 0))

        self.log = ctk.CTkTextbox(
            self,
            height=140,
            fg_color=PANEL,
            text_color=WHITE,
            font=("Consolas", 13),
            wrap="word"
        )
        self.log.pack(
            fill="both", expand=True,
            padx=30, pady=10
        )
        self.log.configure(state="disabled")

        # Buttons
        controls = ctk.CTkFrame(self, fg_color=BG)
        controls.pack(pady=15)

        self.start_button = ctk.CTkButton(
            controls,
            text="ACTIVATE JARVIS",
            command=self.start_jarvis,
            fg_color="#007B9E",
            hover_color="#009BC0",
            width=200,
            height=42
        )
        self.start_button.pack(side="left", padx=10)

        self.stop_button = ctk.CTkButton(
            controls,
            text="SHUT DOWN",
            command=self.stop_jarvis,
            fg_color="#8B2635",
            hover_color="#B83245",
            width=200,
            height=42,
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=10)

        self.protocol("WM_DELETE_WINDOW", self.close_app)

        self.animate_reactor()
        self.update_metrics()
        self.process_messages()

    def animate_reactor(self):
        self.canvas.delete("all")

        center = 150

        for radius in [65, 85, 105, 130]:
            self.canvas.create_oval(
                center-radius, center-radius,
                center+radius, center+radius,
                outline="#164B66",
                width=1
            )

        for i in range(8):
            start = self.angle + i * 45

            self.canvas.create_arc(
                25, 25, 275, 275,
                start=start,
                extent=30,
                outline=CYAN,
                style="arc",
                width=3
            )

        for i in range(6):
            start = -self.angle + i * 60

            self.canvas.create_arc(
                55, 55, 245, 245,
                start=start,
                extent=38,
                outline="#008FB8",
                style="arc",
                width=5
            )

        pulse = 38 + 5 * math.sin(
            math.radians(self.angle * 2)
        )

        self.canvas.create_oval(
            center-pulse, center-pulse,
            center+pulse, center+pulse,
            fill="#07536E",
            outline=CYAN,
            width=3
        )

        self.canvas.create_text(
            center, center,
            text="AI",
            fill=WHITE,
            font=("Consolas", 25, "bold")
        )

        self.angle = (self.angle + 2) % 360
        self.after(40, self.animate_reactor)

    def update_metrics(self):
        battery = psutil.sensors_battery()

        values = {
            "CPU": psutil.cpu_percent(),
            "RAM": psutil.virtual_memory().percent,
            "DISK": psutil.disk_usage("C:\\").percent,
            "BATTERY": battery.percent if battery else None
        }

        for name, value in values.items():
            text = f"{value:.1f}%" if value is not None else "N/A"
            self.metric_labels[name].configure(text=text)

        self.after(1000, self.update_metrics)

    def add_log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def start_jarvis(self):
        if self.process and self.process.poll() is None:
            return

        try:
            self.process = subprocess.Popen(
                [sys.executable, "-u", "main.py"],
                cwd=str(PROJECT),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            self.status.configure(
                text="SESSION STARTING",
                text_color="#00FFAA"
            )

            self.start_button.configure(state="disabled")
            self.stop_button.configure(state="normal")

            threading.Thread(
                target=self.read_output,
                args=(self.process,),
                daemon=True
            ).start()

        except Exception as e:
            self.add_log(f"Startup error: {e}")

    def read_output(self, process):
        for line in process.stdout:
            self.messages.put(("log", line.rstrip()))

        process.wait()
        self.messages.put(("offline", process))

    def process_messages(self):
        while not self.messages.empty():
            kind, value = self.messages.get()

            if kind == "log":
                self.add_log(value)

                if value.startswith("JARVIS:"):
                    self.status.configure(
                        text="JARVIS ONLINE",
                        text_color="#00FFAA"
                    )

            elif kind == "offline":
                if value is self.process:
                    self.status.configure(
                        text="SYSTEM OFFLINE",
                        text_color=CYAN
                    )
                    self.start_button.configure(state="normal")
                    self.stop_button.configure(state="disabled")

        self.after(100, self.process_messages)

    def stop_jarvis(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            self.add_log("Shutdown requested.")
            self.status.configure(text="SHUTTING DOWN")

    def close_app(self):
        self.stop_jarvis()
        self.destroy()


if __name__ == "__main__":
    app = JarvisGUI()
    app.mainloop()
