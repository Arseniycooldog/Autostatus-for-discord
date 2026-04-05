\# 🛡️ Discord Status Manager v4.0

\*\*A smart, high-performance Rich Presence controller developed by \[ponchikz12](https://github.com/ваше\_имя\_пользователя).\*\*



This application automatically manages your Discord status based on your window activity. It features a modern UI styled after the Discord desktop client and includes advanced filtering to prevent false positives.



\---



\## ✨ Key Features



\* \*\*Smart Activity Detection:\*\* Automatically switches between `Active (Online)`, `Inactive (Idle)`, and `Closed (Offline)` states.

\* \*\*Ultra-Strict Filtering:\*\* Uses Process ID (PID) tracking to ensure the script doesn't detect itself as Discord.

\* \*\*Application Blacklist:\*\* Built-in protection to ignore VS Code, web browsers, and other apps that might contain "Discord" in their window title.

\* \*\*High Performance Mode:\*\* Toggleable refresh rates (0.3s vs 2.0s) to suit your needs.

\* \*\*Modern Discord UI:\*\* Dark-themed interface with a live status indicator dot.



\---



\## 📸 Preview

!\[App Interface](https://via.placeholder.com/400x300?text=Insert+Your+Screenshot+Here)

\*Add a screenshot of your app here to make the repository look professional!\*



\---



\## 🛠️ Installation \& Setup



\### 1. Requirements

Make sure you have \*\*Python 3.8+\*\* installed. You will also need to install the following libraries:



```bash

pip install pygetwindow pypresence psutil

2. Running the App
Simply run the script using Python:

Bash
python main.py
3. Building an Executable (.exe)
If you want to create a standalone file without a console window:

Bash
pip install pyinstaller
pyinstaller --onefile --noconsole main.py
The finished file will be in the dist/ folder.

⚙️ Technical Details
Language: Python 3.x

GUI Framework: Tkinter

Library for RPC: pypresence

Window Tracking: pygetwindow & ctypes (for PID verification)

Process Management: psutil

👤 Author
Developed with ❤️ by ponchikz12.

📜 License
This project is open-source. Feel free to fork and modify!