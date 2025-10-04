"""
Safe Key-logging Demo (Educational)
- Logs only keys typed while the program window has focus.
- Shows keystrokes in a visible text area.
- Buttons: Start Logging, Stop Logging, Clear, Save (explicit).
- Pressing Stop or closing window stops capture.
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import datetime

class SafeKeyLoggerApp:
    def __init__(self, root):
        self.root = root
        root.title("Safe Key Logger (Educational Demo)")
        root.geometry("700x450")
        root.resizable(False, False)

        # State
        self.logging = False
        self.start_time = None

        # Top frame with controls
        ctrl_frame = tk.Frame(root, padx=10, pady=8)
        ctrl_frame.pack(fill="x")

        self.start_btn = tk.Button(ctrl_frame, text="▶ Start Logging", command=self.start_logging, width=15)
        self.start_btn.grid(row=0, column=0, padx=6)

        self.stop_btn = tk.Button(ctrl_frame, text="⏸ Stop Logging", command=self.stop_logging, width=15, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=6)

        clear_btn = tk.Button(ctrl_frame, text="🧹 Clear", command=self.clear_log, width=12)
        clear_btn.grid(row=0, column=2, padx=6)

        save_btn = tk.Button(ctrl_frame, text="💾 Save to File", command=self.save_log, width=15)
        save_btn.grid(row=0, column=3, padx=6)

        help_btn = tk.Button(ctrl_frame, text="ℹ️ Info", command=self.show_info, width=8)
        help_btn.grid(row=0, column=4, padx=6)

        # Instructions label
        instr = tk.Label(root, text="Click 'Start Logging', then type anywhere inside the text box below. Only keys typed here will be recorded.", anchor="w")
        instr.pack(fill="x", padx=10)

        # Text area to display keystrokes
        self.text = tk.Text(root, wrap="word", font=("Consolas", 12), padx=8, pady=8)
        self.text.pack(fill="both", expand=True, padx=10, pady=(6,10))

        # Bindings for keys - bound but only active when logging is True
        # We'll bind to the text widget (so it only captures keys when text widget has focus).
        self.text.bind("<Key>", self.on_key_event)
        # Ensure the text widget initially has focus so typing goes there
        self.text.focus_set()

        # When closing, ensure we stop cleanly
        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_key_event(self, event):
        """Handle visible key events when logging is enabled."""
        if not self.logging:
            return  # ignore when not logging

        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # event.char may be empty for special keys (like Shift)
        char = event.char if event.char and event.char != '\x00' else None
        keysym = event.keysym  # readable name for special keys

        # Format recorded entry
        if char and char.isprintable():
            log_entry = f"[{ts}] CHAR: '{char}' (keysym={keysym})\n"
        else:
            log_entry = f"[{ts}] SPECIAL: <{keysym}>\n"

        # Insert at end and scroll
        self.text.insert("end", log_entry)
        self.text.see("end")
        # Also allow the actual character to appear normally in the text widget:
        # Prevent the default insertion for printable chars being inserted twice:
        # We will not stop default behavior — acceptable for demo (if you prefer,
        # you could prevent default insert by returning "break" and manage display yourself).

    def start_logging(self):
        if self.logging:
            return
        self.logging = True
        self.start_time = datetime.datetime.now()
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.text.insert("end", f"--- Logging started at {self.start_time.strftime('%Y-%m-%d %H:%M:%S')} ---\n")
        self.text.see("end")

    def stop_logging(self):
        if not self.logging:
            return
        self.logging = False
        stop_time = datetime.datetime.now()
        self.stop_btn.config(state="disabled")
        self.start_btn.config(state="normal")
        self.text.insert("end", f"--- Logging stopped at {stop_time.strftime('%Y-%m-%d %H:%M:%S')} ---\n")
        self.text.see("end")

    def clear_log(self):
        if messagebox.askyesno("Clear Log", "Clear the displayed log?"):
            self.text.delete("1.0", "end")

    def save_log(self):
        # Ask user where to save and explicitly confirm
        if not self.text.get("1.0", "end").strip():
            messagebox.showwarning("Nothing to save", "There is no logged text to save.")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save keystroke log as..."
        )
        if not filepath:
            return

        # Save contents
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(self.text.get("1.0", "end"))
            messagebox.showinfo("Saved", f"Log saved to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Error saving file", str(e))

    def show_info(self):
        messagebox.showinfo(
            "About this Demo",
            ("This is a safe, educational key-logging demo.\n\n"
             "- It records keystrokes only while 'Start Logging' is active and\n"
             "  only captures keys typed inside this program's text box.\n"
             "- It is NOT a system-wide or stealth keylogger.\n\n"
             "Use on your own machine for learning/testing only.")
        )

    def on_close(self):
        if self.logging:
            if not messagebox.askyesno("Exit", "Logging is still active. Stop and exit?"):
                return
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = SafeKeyLoggerApp(root)
    root.mainloop()
