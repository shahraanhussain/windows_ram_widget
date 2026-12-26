# Windows RAM Widget

A lightweight, zero-dependency Windows desktop widget built with Python’s `tkinter` and `ctypes` (`GlobalMemoryStatusEx`) to monitor real-time RAM usage. It displays your live memory percentage, used/total GB, and a 40-second color-coded sparkline graph—no external packages like `psutil` required.

## Features

- **Real-time Monitoring:** Polls system memory every second (configurable via `poll_ms`).
- **Color-Coded Sparkline:** Visualizes the last 40 seconds of RAM usage, shifting colors as load increases (green/blue < 70%, amber < 88%, red ≥ 88%).
- **Zero Dependencies:** Uses only Python's standard library and the native Windows API.
- **Minimalist & Draggable:** Click and drag anywhere on the widget to reposition it on your screen.
- **Context Menu:** Right-click to toggle **Always on Top** or **Exit**.

## Requirements

- Windows 10 or Windows 11
- Python 3.x (with `tkinter` included, which is the default on Windows)

## How to Run on Windows

### Option 1: Detached via PowerShell (Recommended)
Runs the widget independently so it stays open even after you close the terminal:

```powershell
Start-Process -FilePath "pythonw.exe" -ArgumentList "WINDOWS_WIDGET\ram_widget.py" -WindowStyle Hidden
```

*(Adjust the path if you are already inside the `WINDOWS_WIDGET` folder.)*

### Option 2: Detached via Command Prompt (CMD)
```cmd
start "" pythonw "WINDOWS_WIDGET\ram_widget.py"
```

### Option 3: One-Click VBScript Launcher
Create a file named `start_ram_widget.vbs` inside your `WINDOWS_WIDGET` folder with the following content:

```vbscript
Set shell = CreateObject("WScript.Shell")
shell.Run "pythonw.exe ""WINDOWS_WIDGET\ram_widget.py""", 0, False
```

Double-click `start_ram_widget.vbs` to launch the widget silently with no console window.

### Option 4: Direct Run
```powershell
pythonw ram_widget.py
```

*(Note: Running with `python` instead of `pythonw` will keep a console window open in the background and close the widget if you close the terminal.)*

## Auto-Start on Windows Login

1. Press `Win + R`, type `shell:startup`, and press **Enter**.
2. Right-click inside the Startup folder and select **New > Shortcut**.
3. Enter the target path (replace with the actual path on your PC):
   ```text
   pythonw.exe "C:\Users\abc\Desktop\Shahraan_code_base\WINDOWS_WIDGET\ram_widget.py"
   ```
4. Name the shortcut (e.g., `RAM Widget`) and click **Finish**.

## Controls

- **Left-Click + Drag:** Move the widget anywhere on your desktop.
- **Right-Click:** Open menu to toggle **Always on Top** or **Exit**.

## Customization

To change how often the widget updates, edit the `poll_ms` argument at the bottom of `ram_widget.py` (value is in milliseconds):

```python
RamWidget(root, poll_ms=1000)  # 1000ms = 1 second
```

## License

This project is open source and available for personal use.
