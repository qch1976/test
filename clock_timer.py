import tkinter as tk
from tkinter import messagebox
import time
import threading

class ClockTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Clock and Countdown Timer")
        self.create_widgets()
        self.update_clock()

    def create_widgets(self):
        # Clock display
        self.clock_label = tk.Label(self.root, text="", font=("Arial", 30))
        self.clock_label.pack(pady=10)

        # Countdown section
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="Countdown (minutes, 1-60):").grid(row=0, column=0)
        self.minutes_entry = tk.Entry(frame, width=5)
        self.minutes_entry.grid(row=0, column=1)
        self.start_btn = tk.Button(frame, text="Start Countdown", command=self.start_countdown)
        self.start_btn.grid(row=0, column=2)

        self.countdown_label = tk.Label(self.root, text="", font=("Arial", 24), fg="blue")
        self.countdown_label.pack(pady=15)

        self.running = False
        self.timer_thread = None

    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.clock_label.config(text="Time: " + current_time)
        self.root.after(1000, self.update_clock)

    def start_countdown(self):
        if self.running:
            messagebox.showwarning("Timer running", "Countdown is already running.")
            return
        try:
            mins = int(self.minutes_entry.get())
            if not (1 <= mins <= 60):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid", "Please enter a number between 1 and 60.")
            return
        self.running = True
        self.timer_thread = threading.Thread(target=self.run_countdown, args=(mins*60,), daemon=True)
        self.timer_thread.start()

    def run_countdown(self, seconds):
        for t in range(seconds, -1, -1):
            mins, secs = divmod(t, 60)
            time_str = f"{mins:02d}:{secs:02d}"
            self.countdown_label.config(text="Countdown: " + time_str)
            time.sleep(1)
        self.countdown_label.config(text="Countdown: 00:00")
        self.running = False
        messagebox.showinfo("Countdown Finished", "Time's up!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ClockTimerApp(root)
    root.mainloop()