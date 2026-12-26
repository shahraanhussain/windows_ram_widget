import ctypes
import tkinter as tk
from collections import deque


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


def get_ram_stats():
    stat = MEMORYSTATUSEX()
    stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
        raise OSError("GlobalMemoryStatusEx failed")
    total_gb = stat.ullTotalPhys / (1024 ** 3)
    avail_gb = stat.ullAvailPhys / (1024 ** 3)
    used_gb = total_gb - avail_gb
    pct = int(stat.dwMemoryLoad)
    return pct, used_gb, total_gb


class RamWidget:
    def __init__(self, root: tk.Tk, poll_ms: int = 1000):
        self.root = root
        self.poll_ms = poll_ms
        self.history = deque([0] * 40, maxlen=40)
        self._drag_x = 0
        self._drag_y = 0
        self.always_on_top = True

        self.root.overrideredirect(True)
        self.root.attributes("-topmost", self.always_on_top)
        self.root.attributes("-alpha", 0.92)
        self.root.configure(bg="#111827")

        # Position near top-right of primary screen
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        self.root.geometry(f"250x112+{sw - 270}+40")

        frame = tk.Frame(self.root, bg="#111827", padx=12, pady=10, highlightthickness=1, highlightbackground="#374151")
        frame.pack(fill="both", expand=True)

        header = tk.Frame(frame, bg="#111827")
        header.pack(fill="x")

        self.title_lbl = tk.Label(header, text="RAM USAGE", fg="#9CA3AF", bg="#111827", font=("Segoe UI", 8, "bold"))
        self.title_lbl.pack(side="left")

        self.pct_lbl = tk.Label(header, text="--%", fg="#38BDF8", bg="#111827", font=("Segoe UI", 12, "bold"))
        self.pct_lbl.pack(side="right")

        self.detail_lbl = tk.Label(frame, text="0.0 / 0.0 GB", fg="#E5E7EB", bg="#111827", font=("Consolas", 9))
        self.detail_lbl.pack(anchor="w", pady=(2, 6))

        self.canvas = tk.Canvas(frame, width=224, height=34, bg="#1F2937", highlightthickness=0)
        self.canvas.pack(fill="x")

        # Drag & context menu bindings
        for w in (self.root, frame, header, self.title_lbl, self.pct_lbl, self.detail_lbl, self.canvas):
            w.bind("<ButtonPress-1>", self._start_drag)
            w.bind("<B1-Motion>", self._on_drag)
            w.bind("<Button-3>", self._show_menu)

        self.menu = tk.Menu(self.root, tearoff=0, bg="#1F2937", fg="#F9FAFB")
        self.menu.add_command(label="Toggle Always on Top", command=self._toggle_topmost)
        self.menu.add_separator()
        self.menu.add_command(label="Exit", command=self.root.destroy)

        self._update()

    def _start_drag(self, event):
        self._drag_x = event.x_root - self.root.winfo_x()
        self._drag_y = event.y_root - self.root.winfo_y()

    def _on_drag(self, event):
        x = event.x_root - self._drag_x
        y = event.y_root - self._drag_y
        self.root.geometry(f"+{x}+{y}")

    def _toggle_topmost(self):
        self.always_on_top = not self.always_on_top
        self.root.attributes("-topmost", self.always_on_top)

    def _show_menu(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)

    def _draw_sparkline(self, pct: int):
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 224)
        h = max(c.winfo_height(), 34)

        color = "#22C55E" if pct < 70 else ("#F59E0B" if pct < 88 else "#EF4444")
        n = len(self.history)
        step = w / max(n - 1, 1)

        points = []
        for i, val in enumerate(self.history):
            x = i * step
            y = h - (max(0, min(100, val)) / 100.0) * (h - 4) - 2
            points.extend([x, y])

        if len(points) >= 4:
            poly = points + [w, h, 0, h]
            c.create_polygon(poly, fill=color, stipple="gray25", outline="")
            c.create_line(points, fill=color, width=2, smooth=True)

    def _update(self):
        try:
            pct, used_gb, total_gb = get_ram_stats()
            self.history.append(pct)
            color = "#38BDF8" if pct < 70 else ("#FBBF24" if pct < 88 else "#F87171")
            self.pct_lbl.config(text=f"{pct}%", fg=color)
            self.detail_lbl.config(text=f"{used_gb:.1f} / {total_gb:.1f} GB avail/used-basis")
            self._draw_sparkline(pct)
        except Exception as exc:
            self.detail_lbl.config(text=f"Err: {exc}")
        self.root.after(self.poll_ms, self._update)


if __name__ == "__main__":
    root = tk.Tk()
    RamWidget(root, poll_ms=1000)
    root.mainloop()
