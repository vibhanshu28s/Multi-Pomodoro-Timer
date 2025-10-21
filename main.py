import tkinter as tk
from tkinter import ttk, messagebox
import platform
import json
import os

# For sound on Mac
if platform.system() == 'Darwin':  # Mac
    import os as os_sound
else:  # Windows
    import winsound


class TimerTab:
    """Individual timer instance"""

    def __init__(self, parent_frame, timer_id, on_delete_callback):
        self.frame = parent_frame
        self.timer_id = timer_id
        self.on_delete_callback = on_delete_callback

        # Timer state variables
        self.timer_running = False
        self.timer_paused = False
        self.remaining_seconds = 0
        self.pomodoro_mode = False
        self.is_break = False
        self.custom_work_duration = 0
        self.custom_break_duration = 900

        self.create_widgets()

    def create_widgets(self):
        # Time Display Frame
        display_frame = tk.Frame(self.frame, bg="lightgray", relief="sunken", bd=3)
        display_frame.pack(pady=20, padx=40)

        self.time_display = tk.Label(display_frame, text="00:00:00",
                                     font=("Arial", 54, "bold"),
                                     fg="black", bg="lightgray",
                                     padx=30, pady=20)
        self.time_display.pack()

        # Status Label
        self.status_label = tk.Label(self.frame, text="Ready",
                                     font=("Arial", 13, "bold"), fg="green")
        self.status_label.pack(pady=5)

        # Time Input Frame
        input_frame = tk.Frame(self.frame)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Hours:", font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.hour_entry = tk.Entry(input_frame, width=6, font=("Arial", 12), justify='center')
        self.hour_entry.insert(0, "0")
        self.hour_entry.grid(row=0, column=1, padx=5)

        tk.Label(input_frame, text="Minutes:", font=("Arial", 11)).grid(row=0, column=2, padx=5)
        self.min_entry = tk.Entry(input_frame, width=6, font=("Arial", 12), justify='center')
        self.min_entry.insert(0, "25")
        self.min_entry.grid(row=0, column=3, padx=5)

        tk.Label(input_frame, text="Seconds:", font=("Arial", 11)).grid(row=0, column=4, padx=5)
        self.sec_entry = tk.Entry(input_frame, width=6, font=("Arial", 12), justify='center')
        self.sec_entry.insert(0, "0")
        self.sec_entry.grid(row=0, column=5, padx=5)

        # Checkbox for Custom Pomodoro Mode
        self.custom_pomodoro_var = tk.BooleanVar()
        self.custom_pomodoro_check = tk.Checkbutton(
            self.frame,
            text="Apply Pomodoro (auto 15-min break after each cycle)",
            variable=self.custom_pomodoro_var,
            font=("Arial", 10)
        )
        self.custom_pomodoro_check.pack(pady=5)

        # Button Frame
        button_frame = tk.Frame(self.frame)
        button_frame.pack(pady=15)

        self.start_btn = ttk.Button(button_frame, text="▶ Start",
                                    command=self.start_timer, width=12)
        self.start_btn.grid(row=0, column=0, padx=8)

        self.pause_btn = ttk.Button(button_frame, text="⏸ Pause",
                                    command=self.pause_timer, width=12)
        self.pause_btn.grid(row=0, column=1, padx=8)

        self.reset_btn = ttk.Button(button_frame, text="↻ Reset",
                                    command=self.reset_timer, width=12)
        self.reset_btn.grid(row=0, column=2, padx=8)

        # Pomodoro Button
        self.pomodoro_btn = ttk.Button(self.frame,
                                       text="🍅 Quick Pomodoro (1h Work / 15min Break)",
                                       command=self.start_pomodoro, width=40)
        self.pomodoro_btn.pack(pady=10)

        # Delete Timer Button
        self.delete_btn = ttk.Button(self.frame,
                                     text="🗑 Delete This Timer",
                                     command=lambda: self.on_delete_callback(self.timer_id),
                                     width=30)
        self.delete_btn.pack(pady=5)

    def start_timer(self):
        if not self.timer_running:
            if self.remaining_seconds == 0:
                try:
                    hours = int(self.hour_entry.get())
                    minutes = int(self.min_entry.get())
                    seconds = int(self.sec_entry.get())
                    self.remaining_seconds = hours * 3600 + minutes * 60 + seconds

                    if self.custom_pomodoro_var.get():
                        self.pomodoro_mode = True
                        self.is_break = False
                        self.custom_work_duration = self.remaining_seconds
                        self.status_label.config(text="🍅 Custom Pomodoro: Work Time", fg="green")
                    else:
                        self.pomodoro_mode = False

                except ValueError:
                    messagebox.showerror("Error", "Please enter valid numbers")
                    return

            if self.remaining_seconds > 0:
                self.timer_running = True
                self.timer_paused = False
                if not self.pomodoro_mode:
                    self.status_label.config(text="⏱ Timer Running...", fg="green")
                elif self.is_break:
                    self.status_label.config(text="☕ Pomodoro: Break Time", fg="blue")
                else:
                    self.status_label.config(text="🍅 Pomodoro: Work Time", fg="green")
                self.countdown()

    def pause_timer(self):
        if self.timer_running:
            self.timer_running = False
            self.timer_paused = True
            self.status_label.config(text="⏸ Paused", fg="orange")

    def reset_timer(self):
        self.timer_running = False
        self.timer_paused = False
        self.remaining_seconds = 0
        self.pomodoro_mode = False
        self.is_break = False
        self.time_display.config(text="00:00:00")
        self.status_label.config(text="✓ Ready", fg="green")

    def start_pomodoro(self):
        self.pomodoro_mode = True
        self.is_break = False
        self.remaining_seconds = 3600
        self.custom_work_duration = 3600
        self.timer_running = True
        self.status_label.config(text="🍅 Pomodoro: Work Time (1 hour)", fg="green")
        self.countdown()

    def countdown(self):
        if self.timer_running and self.remaining_seconds > 0:
            hours = self.remaining_seconds // 3600
            minutes = (self.remaining_seconds % 3600) // 60
            seconds = self.remaining_seconds % 60

            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.time_display.config(text=time_str)

            self.remaining_seconds -= 1
            self.frame.after(1000, self.countdown)

        elif self.timer_running and self.remaining_seconds == 0:
            self.timer_running = False
            self.play_sound()

            if self.pomodoro_mode:
                if not self.is_break:
                    work_mins = self.custom_work_duration // 60
                    messagebox.showinfo("Work Done!",
                                        f"Timer {self.timer_id}: Great job! You completed {work_mins} minutes of work.\nStarting 15-minute break.")
                    self.is_break = True
                    self.remaining_seconds = self.custom_break_duration
                    self.timer_running = True
                    self.status_label.config(text="☕ Pomodoro: Break Time (15 min)", fg="blue")
                    self.countdown()
                else:
                    work_mins = self.custom_work_duration // 60
                    messagebox.showinfo("Break Done!",
                                        f"Timer {self.timer_id}: Break is over! Starting new {work_mins}-minute work session.")
                    self.is_break = False
                    self.remaining_seconds = self.custom_work_duration
                    self.timer_running = True

                    if self.custom_work_duration >= 3600:
                        hours = self.custom_work_duration // 3600
                        self.status_label.config(text=f"🍅 Pomodoro: Work Time ({hours}h)", fg="green")
                    else:
                        mins = self.custom_work_duration // 60
                        self.status_label.config(text=f"🍅 Pomodoro: Work Time ({mins}min)", fg="green")
                    self.countdown()
            else:
                messagebox.showinfo("Timer Complete!", f"Timer {self.timer_id}: Countdown finished!")
                self.status_label.config(text="✓ Completed!", fg="red")
                self.time_display.config(text="00:00:00")

    def play_sound(self):
        try:
            if platform.system() == 'Darwin':
                os.system('afplay /System/Library/Sounds/Glass.aiff')
            else:
                import winsound
                winsound.Beep(1000, 1000)
        except:
            print('\a')

    def get_state(self):
        """Return current state as dictionary"""
        return {
            'remaining_seconds': self.remaining_seconds,
            'timer_paused': self.timer_paused,
            'pomodoro_mode': self.pomodoro_mode,
            'is_break': self.is_break,
            'custom_work_duration': self.custom_work_duration,
            'custom_break_duration': self.custom_break_duration,
            'custom_pomodoro_enabled': self.custom_pomodoro_var.get()
        }

    def load_state(self, state):
        """Load state from dictionary"""
        self.remaining_seconds = state.get('remaining_seconds', 0)
        self.timer_paused = state.get('timer_paused', False)
        self.pomodoro_mode = state.get('pomodoro_mode', False)
        self.is_break = state.get('is_break', False)
        self.custom_work_duration = state.get('custom_work_duration', 0)
        self.custom_break_duration = state.get('custom_break_duration', 900)
        self.custom_pomodoro_var.set(state.get('custom_pomodoro_enabled', False))

        if self.remaining_seconds > 0:
            hours = self.remaining_seconds // 3600
            minutes = (self.remaining_seconds % 3600) // 60
            seconds = self.remaining_seconds % 60
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.time_display.config(text=time_str)

            if self.pomodoro_mode:
                if self.is_break:
                    self.status_label.config(text="☕ Paused: Break Time", fg="blue")
                else:
                    self.status_label.config(text="🍅 Paused: Work Time", fg="orange")
            else:
                self.status_label.config(text="⏸ Paused", fg="orange")


class PomodoroTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi Pomodoro Timer")
        self.root.geometry("550x620")
        self.root.resizable(False, False)

        self.state_file = "multi_timer_state.json"
        self.timers = {}
        self.timer_counter = 0

        # Title
        title_label = tk.Label(self.root, text="Multi Pomodoro Timer",
                               font=("Arial", 22, "bold"), pady=10)
        title_label.pack()

        # Button to add new timer
        add_timer_btn = ttk.Button(self.root, text="➕ Add New Timer",
                                   command=self.add_timer, width=30)
        add_timer_btn.pack(pady=10)

        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=1, fill='both', padx=10, pady=10)

        # Load saved state
        self.load_all_states()

        # If no timers exist, create first one
        if not self.timers:
            self.add_timer()

        # Bind window close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def add_timer(self):
        """Add a new timer tab"""
        self.timer_counter += 1
        timer_id = self.timer_counter

        # Create frame for this timer
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text=f"Timer {timer_id}")

        # Create timer instance
        timer = TimerTab(frame, timer_id, self.delete_timer)
        self.timers[timer_id] = timer

        # Select the newly created tab
        self.notebook.select(frame)

    def delete_timer(self, timer_id):
        """Delete a specific timer"""
        if len(self.timers) <= 1:
            messagebox.showwarning("Cannot Delete",
                                   "You must have at least one timer!")
            return

        result = messagebox.askyesno("Delete Timer",
                                     f"Are you sure you want to delete Timer {timer_id}?")
        if result:
            # Find and remove the tab
            timer = self.timers[timer_id]
            for i in range(self.notebook.index("end")):
                if self.notebook.tab(i, "text") == f"Timer {timer_id}":
                    self.notebook.forget(i)
                    break

            # Remove from dictionary
            del self.timers[timer_id]

    def save_all_states(self):
        """Save all timer states to JSON"""
        states = {}
        for timer_id, timer in self.timers.items():
            states[str(timer_id)] = timer.get_state()

        try:
            with open(self.state_file, 'w') as f:
                json.dump({
                    'timer_counter': self.timer_counter,
                    'timers': states
                }, f)
        except Exception as e:
            print(f"Error saving states: {e}")

    def load_all_states(self):
        """Load all timer states from JSON"""
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, 'r') as f:
                    data = json.load(f)

                self.timer_counter = data.get('timer_counter', 0)
                saved_timers = data.get('timers', {})

                has_active_timers = False

                for timer_id_str, state in saved_timers.items():
                    timer_id = int(timer_id_str)

                    # Create frame for this timer
                    frame = ttk.Frame(self.notebook)
                    self.notebook.add(frame, text=f"Timer {timer_id}")

                    # Create timer instance and load state
                    timer = TimerTab(frame, timer_id, self.delete_timer)
                    timer.load_state(state)
                    self.timers[timer_id] = timer

                    if state.get('remaining_seconds', 0) > 0:
                        has_active_timers = True

                if has_active_timers:
                    messagebox.showinfo("Timers Restored",
                                        "Your previous timer states have been restored!\nClick Start on any timer to resume.")

            except Exception as e:
                print(f"Error loading states: {e}")

    def on_closing(self):
        """Handle window close event"""
        self.save_all_states()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroTimerApp(root)
    root.mainloop()