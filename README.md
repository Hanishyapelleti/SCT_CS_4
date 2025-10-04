# 🔒 Safe Key Logger (Educational Demo)

This is a **safe and educational** key-logging demonstration application built with **Python** and **Tkinter**. Its primary purpose is to illustrate how keystroke capture works within the controlled environment of a single GUI application, without posing a security risk like a typical malicious keylogger.

## ✨ Features

* **GUI Control:** Simple interface with clear **Start**, **Stop**, **Clear**, and **Save** buttons.
* **Window Focus Only:** The program only logs keystrokes typed *inside the main text area* of the application window. It does **not** capture keystrokes system-wide (e.g., in other browsers, documents, or apps).
* **Visible Output:** Keystrokes are immediately visible in the large text box, along with a timestamp.
* **Timestamping:** Each recorded keystroke is logged with the exact date and time.
* **Special Key Recognition:** Logs the `keysym` (readable name) for non-printable keys like `<Shift>`, `<Return>`, `<Alt>`, etc.
* **Explicit Saving:** Log data can be explicitly saved to a `.txt` file via a dedicated button.
* **Clean Exit:** Automatically stops logging upon closing the window.

---

## 🛑 Important Educational Disclaimer

**This tool is NOT a stealth or malicious keylogger.**

* It is designed **for educational use only** to demonstrate the mechanics of capturing keyboard events in a controlled environment.
* It operates transparently and only captures keys directed at its own text field, making it entirely safe and non-invasive.

---

## 💻 Installation and Setup

### Prerequisites

You need **Python 3.x** installed on your system. **Tkinter** is included with standard Python installations.

### Running the Application

1.  **Save the code:** Save the provided Python code as a file named `p4.py` (or `keylogger_demo.py`).
2.  **Run from the command line:** Open your terminal or command prompt, navigate to the directory where you saved the file, and execute:

    ```bash
    python p4.py
    ```

---

## 💡 How to Use

1.  **Start Logging:** Click the **"▶ Start Logging"** button. The button will become disabled, and the **"⏸ Stop Logging"** button will become enabled. A start time entry will appear in the text area.
2.  **Type:** Click into the large text area and begin typing. You will see both the characters you type and the detailed log entries appear simultaneously.
3.  **Stop Logging:** Click the **"⏸ Stop Logging"** button to end the capture session.
4.  **Save Log:** Click **"💾 Save to File"** to export the entire contents of the text area (including start/stop times and all logged keystrokes) to a `.txt` file.
5.  **Clear Log:** Click **"🧹 Clear"** to erase the text area contents.

## ⚙️ Code Functionality Overview

* **`__init__`**: Sets up the Tkinter GUI, buttons, and the main text widget. It also binds the `WM_DELETE_WINDOW` protocol to handle a clean exit.
* **`on_key_event(event)`**: This is the core logging function. It is bound to the `<Key>` event of the text widget. It checks the `self.logging` state and, if active, formats a timestamped log entry using `event.char` (for printable keys) and `event.keysym` (for special keys).
* **`start_logging()` / `stop_logging()`**: Simple state management functions that update the `self.logging` boolean, enable/disable buttons, and insert session markers into the log.
* **`save_log()`**: Opens a file dialog (`filedialog.asksaveasfilename`) and writes the entire content of the text area to the chosen file.
