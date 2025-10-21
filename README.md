# Multi-Pomodoro-Timer

# Multi Pomodoro Timer 🍅
A feature-rich, multi-tab Pomodoro timer application built with Python and Tkinter. Manage multiple timers simultaneously, apply the Pomodoro Technique with customizable intervals, and never lose your progress with automatic state persistence.

# Features
# 🎯 Core Functionality

Multiple Independent Timers: Create unlimited timer tabs, each running independently with separate controls

Customizable Countdown: Set hours, minutes, and seconds for any duration

Pause & Resume: Pause timers and resume from the exact same point without losing progress

State Persistence: Automatically saves all timer states when closing the app and restores them on restart

# 🍅 Pomodoro Technique

Quick Pomodoro Mode: Pre-configured 1-hour work sessions with automatic 15-minute breaks

Custom Pomodoro: Apply Pomodoro technique to any custom timer duration

Automatic Cycling: Seamlessly alternates between work sessions and breaks

Smart Notifications: Audio alerts and popup messages when work/break periods complete

# 🎨 User Interface

Clean Tab Interface: Easy navigation between multiple timers using tab system

Large Display: Clear, bold time display for easy viewing

Status Indicators: Real-time status updates showing current timer state

macOS Compatible: Full support for macOS with proper button rendering using ttk widgets

# 🔊 Audio Alerts

Cross-Platform Sound: Platform-specific sound alerts (macOS uses system sounds, Windows uses beep)

Work Completion Alerts: Sound notification when work sessions finish

Break End Alerts: Sound notification when break periods complete

# Requirements
Python 3.6 or higher

Tkinter (usually comes pre-installed with Python)

No external dependencies required

# Installation
Clone this repository:

bash
git clone https://github.com/yourusername/multi-pomodoro-timer.git
cd multi-pomodoro-timer
Run the application:

bash
python pomodoro_timer.py
Usage
Creating Multiple Timers

Click "➕ Add New Timer" to create a new timer tab

Switch between timers using the tab interface

Each timer operates independently

Basic Timer Mode

Enter your desired time (hours, minutes, seconds)

Click "▶ Start" to begin countdown

Use "⏸ Pause" to pause and save state

Click "↻ Reset" to clear the timer

Custom Pomodoro Mode

Set your preferred work duration

Check "Apply Pomodoro" checkbox

Click "▶ Start"

Timer automatically adds 15-minute breaks after each work session

Quick Pomodoro (1h/15min)

Click "🍅 Quick Pomodoro" button for instant 1-hour work session

Automatically cycles through work and break periods

Managing Timers

Delete Timer: Click "🗑 Delete This Timer" on any tab (minimum 1 timer required)

Auto-Save: Timer states automatically save when paused or on app close

Auto-Restore: All active timers restore on app restart

Technical Details
GUI Framework: Tkinter with ttk widgets for cross-platform compatibility

State Management: JSON-based persistence in multi_timer_state.json

Timer Mechanism: Non-blocking countdown using after() method

Multi-Threading: Independent timer loops for concurrent operation

File Structure
text
multi-pomodoro-timer/
│
├── pomodoro_timer.py          # Main application file
├── multi_timer_state.json     # Auto-generated state file (created on first save)
└── README.md                   # This file
Platform Support
✅ macOS (fully tested)

✅ Windows

✅ Linux

Contributing
Contributions are welcome! Feel free to:

Report bugs

Suggest new features

Submit pull requests

# License
MIT License - feel free to use and modify as needed

# Acknowledgments
Built following the Pomodoro Technique developed by Francesco Cirillo, designed to improve focus and productivity through timed work intervals.

Happy Productivity! 🎯🍅
