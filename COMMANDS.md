# ⚡ Arch Assistant - Command Reference

## ⌨️ Global Shortcuts
These work anytime the script is running.

| Shortcut | Action |
| :--- | :--- |
| **Alt + V** | Switch to **Voice Mode** (Microphone listens automatically) |
| **Alt + T** | Switch to **Text Mode** (Type commands in terminal) |

---

## 🗣️ Voice & Text Commands

### 🚀 Applications
| Command | Description |
| :--- | :--- |
| **"Open Firefox"** | Launches Mozilla Firefox. |
| **"Open Brave"** | Launches Brave Browser. |
| **"Open Chrome"** | Launches Google Chrome. |
| **"Open Terminal"** | Opens a new Gnome Terminal window. |
| **"Open Files"** | Opens the file manager (Nautilus). |

### 🔍 Web Search
| Command | Description |
| :--- | :--- |
| **"Google [query]"** | Searches Google for whatever you say/type next. |
| | *Example:* "Google weather in Tokyo" |

### 🤖 Automation (Attendance)
| Command | Description |
| :--- | :--- |
| **"Attendance"** | Runs the automated attendance bot using the saved URL. |
| **"Attendance -l [url]"** | Updates the target URL in the script. |
| | *Example:* `attendance -l https://example.com/form` |

### ⚙️ System & Utilities
| Command | Description |
| :--- | :--- |
| **"What time is it"** | Assistant reads the current system time. |
| **"Voice Mode"** | (Text Mode only) Switches the assistant back to listening. |
| **"Goodbye"** | Stops the assistant safely. |
| **"Code 0"** | **Kill Switch.** Instantly terminates the script. |

---

## 🛠️ Troubleshooting
* **Microphone not working?** Try `Alt+T` to switch to text mode and type.
* **App not opening?** Check if you have the app installed (`which app_name`).
* **Shortcuts not working?** Ensure the terminal window has focus.