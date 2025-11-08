import tkinter as tk
from tkinter import ttk, messagebox
import time
import random
import keyboard
import win32api, win32con, win32gui
import threading
import sys
import os

class AutoClickerApp:
    def __init__(self, master):
        self.master = master
        master.title("Enhanced Multi-Clicker")
        master.geometry("500x900")

        self.clickers = []
        self.setup_ui()

    def setup_ui(self):
        ttk.Label(self.master, text="Number of Clickers:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.num_clickers_var = tk.StringVar(value="1")
        self.num_clickers_entry = ttk.Entry(self.master, textvariable=self.num_clickers_var, width=5)
        self.num_clickers_entry.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.master, text="Set Clickers", command=self.setup_clickers).grid(row=0, column=2, padx=5, pady=5)

        self.clickers_frame = ttk.Frame(self.master)
        self.clickers_frame.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

        self.start_all_button = ttk.Button(self.master, text="Start All", command=self.start_all_clickers)
        self.start_all_button.grid(row=2, column=0, columnspan=3, padx=5, pady=5)

        self.stop_all_button = ttk.Button(self.master, text="Stop All", command=self.stop_all_clickers)
        self.stop_all_button.grid(row=3, column=0, columnspan=3, padx=5, pady=5)

        keyboard.add_hotkey('f6', self.toggle_all_clickers)
        keyboard.add_hotkey('esc', self.stop_all_clickers)

    def setup_clickers(self):
        try:
            num_clickers = int(self.num_clickers_var.get())
            for widget in self.clickers_frame.winfo_children():
                widget.destroy()
            self.clickers = []
            for i in range(num_clickers):
                clicker = AutoClicker(self, i)
                self.clickers.append(clicker)
                clicker.create_ui(self.clickers_frame, row=i)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number of clickers")

    def start_all_clickers(self):
        for clicker in self.clickers:
            clicker.start()

    def stop_all_clickers(self):
        for clicker in self.clickers:
            clicker.stop()

    def toggle_all_clickers(self):
        if any(clicker.running for clicker in self.clickers):
            self.stop_all_clickers()
        else:
            self.start_all_clickers()

class AutoClicker:
    def __init__(self, app, index):
        self.app = app
        self.index = index
        self.running = False
        self.click_interval = 0.9
        self.click_type = 'left'
        self.random_interval = False
        self.random_range = (0.09, 0.1)
        self.click_position = None
        self.target_window = None
        self.click_thread = None
        self.setting_position = False
        self.position_key = 'p'  # Single key for setting position

    def create_ui(self, parent, row):
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, padx=5, pady=5, sticky="w")

        ttk.Label(frame, text=f"Clicker {self.index + 1}:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        ttk.Label(frame, text="Interval:").grid(row=0, column=1, padx=5, pady=5, sticky="w")
        self.interval_var = tk.StringVar(value=str(self.click_interval))
        ttk.Entry(frame, textvariable=self.interval_var, width=5).grid(row=0, column=2, padx=5, pady=5)

        self.random_var = tk.BooleanVar(value=self.random_interval)
        ttk.Checkbutton(frame, text="Random", variable=self.random_var).grid(row=0, column=3, padx=5, pady=5)

        self.click_type_var = tk.StringVar(value=self.click_type)
        ttk.Combobox(frame, textvariable=self.click_type_var, values=["left", "right", "double"], width=8).grid(row=0, column=4, padx=5, pady=5)

        self.set_pos_button = ttk.Button(frame, text="Set Pos", command=self.start_set_position)
        self.set_pos_button.grid(row=0, column=5, padx=5, pady=5)

        self.start_stop_button = ttk.Button(frame, text="Start", command=self.toggle)
        self.start_stop_button.grid(row=0, column=6, padx=5, pady=5)

        self.position_label = ttk.Label(frame, text="Position: Not Set")
        self.position_label.grid(row=1, column=0, columnspan=7, padx=5, pady=5, sticky="w")

    def start_set_position(self):
        if not self.setting_position:
            self.setting_position = True
            self.set_pos_button.config(text="Press 'P'")
            self.position_label.config(text="Move cursor and press 'P'")
            keyboard.on_press_key(self.position_key, self.set_position, suppress=True)

    def set_position(self, e):
        if self.setting_position:
            self.click_position = win32gui.GetCursorPos()
            self.target_window = win32gui.GetForegroundWindow()
            self.setting_position = False
            keyboard.unhook_key(self.position_key)
            self.app.master.after(0, self.update_position_ui)

    def update_position_ui(self):
        self.set_pos_button.config(text="Set Pos")
        if self.click_position:
            window_title = win32gui.GetWindowText(self.target_window)
            self.position_label.config(text=f"Position: {self.click_position} in '{window_title}'")
            print(f"Clicker {self.index + 1} position set to {self.click_position} in '{window_title}'")
        else:
            self.position_label.config(text="Position: Not Set")

    def toggle(self):
        if not self.running:
            self.start()
        else:
            self.stop()

    def start(self):
        if self.click_position:
            try:
                self.click_interval = float(self.interval_var.get())
                self.random_interval = self.random_var.get()
                self.click_type = self.click_type_var.get()
                self.running = True
                self.click_thread = threading.Thread(target=self.click_loop, daemon=True)
                self.click_thread.start()
                self.start_stop_button.config(text="Stop")
                print(f"Clicker {self.index + 1} started")
            except ValueError:
                print(f"Invalid interval for Clicker {self.index + 1}")
        else:
            print(f"Please set position for Clicker {self.index + 1} first")

    def stop(self):
        self.running = False
        if self.click_thread and self.click_thread != threading.current_thread():
            self.click_thread.join()
        self.start_stop_button.config(text="Start")
        print(f"Clicker {self.index + 1} stopped")

    def perform_click(self):
        if self.click_position and self.target_window:
            x_screen, y_screen = self.click_position
            x_client, y_client = win32gui.ScreenToClient(self.target_window, (x_screen, y_screen))
            lparam = (y_client << 16) | (x_client & 0xffff)

            if self.click_type == 'left':
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lparam)
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONUP, 0, lparam)
            elif self.click_type == 'right':
                win32gui.PostMessage(self.target_window, win32con.WM_RBUTTONDOWN, win32con.MK_RBUTTON, lparam)
                win32gui.PostMessage(self.target_window, win32con.WM_RBUTTONUP, 0, lparam)
            elif self.click_type == 'double':
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lparam)
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONUP, 0, lparam)
                time.sleep(0.01)
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lparam)
                win32gui.PostMessage(self.target_window, win32con.WM_LBUTTONUP, 0, lparam)

    def click_loop(self):
        while self.running:
            try:
                self.perform_click()

                if self.random_interval:
                    interval = random.uniform(self.random_range[0], self.random_range[1])
                else:
                    interval = self.click_interval

                time.sleep(interval)
            except Exception as e:
                print(f"Error in Clicker {self.index + 1}: {e}")
                self.stop()
                break

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoClickerApp(root)
    root.mainloop()
