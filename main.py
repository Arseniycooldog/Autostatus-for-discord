import tkinter as tk
from tkinter import font as tkfont
import pygetwindow as gw
from pypresence import Presence
import time
import threading
import os
import psutil
import ctypes

# === SETTINGS ===
TARGET_WINDOW_SUFFIX = " - Discord" 
CLIENT_ID = "1489940193946632312" 
BLACKLIST = ["Visual Studio Code", "Google Chrome", "Firefox", "Microsoft Edge", "Opera"]

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Status manager for discord") 
        self.root.geometry("380x280")
        self.root.resizable(False, False)
        
        # Цвета Discord
        self.bg_dark = "#1e1f22"      # Самый темный
        self.bg_panel = "#2b2d31"     # Цвет панелей
        self.blurple = "#5865f2"      # Фирменный синий
        self.text_white = "#ffffff"   # Белый текст
        self.text_gray = "#b5bac1"    # Серый текст
        
        self.root.configure(bg=self.bg_dark)
        self.my_pid = os.getpid()

        # Шрифты
        self.title_font = tkfont.Font(family="Segoe UI", size=14, weight="bold")
        self.main_font = tkfont.Font(family="Segoe UI", size=10)
        self.footer_font = tkfont.Font(family="Segoe UI", size=8)

        # Переменные
        self.is_active = tk.BooleanVar(value=True) 
        self.is_fast_mode = tk.BooleanVar(value=False) 
        self.current_display_status = "Offline"

        # --- ИНТЕРФЕЙС ---
        
        # Заголовок
        self.header = tk.Label(
            root, text="DISCORD STATUS CONTROL", 
            font=self.title_font, fg=self.blurple, bg=self.bg_dark
        )
        self.header.pack(pady=(20, 10))

        # Основной контейнер (Карточка)
        self.card = tk.Frame(root, bg=self.bg_panel, bd=0, highlightthickness=1, highlightbackground="#3f4147")
        self.card.pack(padx=20, pady=5, fill="both", expand=True)

        # Галочка: Активность
        self.cb_active = tk.Checkbutton(
            self.card, text="Enable Automation", variable=self.is_active,
            font=self.main_font, fg=self.text_white, bg=self.bg_panel,
            activebackground=self.bg_panel, activeforeground=self.blurple,
            selectcolor=self.bg_dark, cursor="hand2", borderwidth=0
        )
        self.cb_active.pack(anchor="w", padx=15, pady=(15, 5))

        # Галочка: Скорость
        self.cb_fast = tk.Checkbutton(
            self.card, text="High Performance Mode", variable=self.is_fast_mode,
            font=self.main_font, fg=self.text_white, bg=self.bg_panel,
            activebackground=self.bg_panel, activeforeground=self.blurple,
            selectcolor=self.bg_dark, cursor="hand2", borderwidth=0
        )
        self.checkbox_style = self.cb_fast # для справки
        self.cb_fast.pack(anchor="w", padx=15, pady=5)

        # Индикатор статуса (Фрейм с текстом и кружком)
        self.status_frame = tk.Frame(self.card, bg=self.bg_panel)
        self.status_frame.pack(anchor="w", padx=15, pady=(10, 15))

        self.status_dot = tk.Canvas(self.status_frame, width=12, height=12, bg=self.bg_panel, highlightthickness=0)
        self.status_dot.pack(side="left", padx=(0, 5))
        self.dot = self.status_dot.create_oval(2, 2, 10, 10, fill="#80848e") # По умолчанию серый

        self.status_text = tk.Label(
            self.status_frame, text="Status: Unknown", 
            font=self.main_font, fg=self.text_gray, bg=self.bg_panel
        )
        self.status_text.pack(side="left")

        # Футер
        self.footer = tk.Label(
            root, text="Developed by ponchikz12 • v4.0", 
            font=self.footer_font, fg="#4f545c", bg=self.bg_dark
        )
        self.footer.pack(side="bottom", pady=10)
        
        # Логика
        self.rpc = None
        self.connect_rpc()
        
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()

    def update_ui_status(self, status):
        """Обновляет кружок и текст в окне программы"""
        colors = {
            "online": "#23a55a", # Зеленый
            "idle": "#f0b232",   # Желтый
            "offline": "#80848e" # Серый
        }
        labels = {
            "online": "Status: Active (Discord)",
            "idle": "Status: Inactive (Background)",
            "offline": "Status: Discord Closed"
        }
        self.status_dot.itemconfig(self.dot, fill=colors.get(status, "#80848e"))
        self.status_text.config(text=labels.get(status, "Status: Unknown"))

    def connect_rpc(self):
        try:
            self.rpc = Presence(CLIENT_ID)
            self.rpc.connect()
        except:
            self.rpc = None

    def get_window_pid(self, window):
        pid = ctypes.c_ulong()
        ctypes.windll.user32.GetWindowThreadProcessId(window._hWnd, ctypes.byref(pid))
        return pid.value

    def is_real_discord(self, window):
        if not window or not window.title: return False
        if self.get_window_pid(window) == self.my_pid: return False
        for app in BLACKLIST:
            if app in window.title: return False
        return TARGET_WINDOW_SUFFIX in window.title

    def monitor_loop(self):
        current_status = None
        while True:
            check_interval = 0.3 if self.is_fast_mode.get() else 2.0
            
            if self.is_active.get() and self.rpc:
                try:
                    all_potential = gw.getWindowsWithTitle("Discord")
                    real_discord_windows = [w for w in all_potential if self.is_real_discord(w)]
                    
                    if not real_discord_windows:
                        new_status = "offline"
                    else:
                        active_w = gw.getActiveWindow()
                        if self.is_real_discord(active_w):
                            new_status = "online"
                        else:
                            new_status = "idle"
                        
                    if new_status != current_status:
                        # Обновляем Discord
                        if new_status == "online":
                            self.rpc.update(state="Made by ponchikz12", details="Status: Online",
                                            large_image="online_icon", large_text="Active")
                        elif new_status == "idle":
                            self.rpc.update(state="Made by ponchikz12", details="Status: Inactive",
                                            large_image="idle_icon", large_text="Idle")
                        elif new_status == "offline":
                            self.rpc.update(state="Made by ponchikz12", details="App: Closed",
                                            large_image="idle_icon", large_text="Full offline")
                        
                        # Обновляем визуальный индикатор в самом окне
                        self.update_ui_status(new_status)
                        current_status = new_status
                except:
                    pass
            elif not self.is_active.get() and current_status is not None:
                try:
                    if self.rpc: self.rpc.clear()
                    self.update_ui_status("offline")
                    current_status = None
                except:
                    pass
            
            time.sleep(check_interval)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()