#!/usr/bin/env python3

# next updates to do : 
# 1. solve terminal prob
# 2.solve help command 
# 3.add more features
# 4.improve voice command


import speech_recognition as sr
import pyttsx3
import subprocess
import os
import sys
import re
import datetime
import threading
import readline
from ctypes import *
from pynput import keyboard

# --- Add 'scripts' folder to path ---
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(current_dir, "scripts"))

# --- Import Custom Modules ---
import apps
import sys_tools
import search

# --- FILE PATHS ---
HISTORY_FILE = os.path.expanduser("~/Arch/.arch_history")
STATE_FILE = os.path.expanduser("~/Arch/.arch_state")

# --- STATE MANAGEMENT (Memory) ---
def load_last_mode():
    """Reads the last used mode from the state file."""
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                mode = f.read().strip()
                if mode in ["voice", "text"]:
                    return mode
        except:
            pass
    return "voice" # Default if file doesn't exist

def save_mode(mode):
    """Saves the current mode to the state file."""
    try:
        with open(STATE_FILE, "w") as f:
            f.write(mode)
    except:
        pass

# --- Global Shared Variables ---
CURRENT_MODE = load_last_mode() # <--- Initialize with saved mode
lock = threading.Lock() 

# --- HISTORY CONFIGURATION ---
if os.path.exists(HISTORY_FILE):
    try:
        readline.read_history_file(HISTORY_FILE)
    except FileNotFoundError:
        pass

# --- 1. Initialization ---
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# --- 2. Keyboard Shortcut Handlers ---
def set_mode_voice():
    global CURRENT_MODE
    with lock:
        if CURRENT_MODE != "voice":
            CURRENT_MODE = "voice"
            save_mode("voice") # <--- Save immediately
            print("\n\n>>> [SHORTCUT] Switched to VOICE Mode (Press Enter) <<<")

def set_mode_text():
    global CURRENT_MODE
    with lock:
        if CURRENT_MODE != "text":
            CURRENT_MODE = "text"
            save_mode("text") # <--- Save immediately
            print("\n\n>>> [SHORTCUT] Switched to TEXT Mode <<<")

hotkey_listener = keyboard.GlobalHotKeys({
    '<alt>+v': set_mode_voice,
    '<alt>+t': set_mode_text
})
hotkey_listener.start()

# --- 3. Core Functions ---
def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    # Hide JACK errors
    original_stderr = sys.stderr
    with open(os.devnull, 'w') as devnull:
        sys.stderr = devnull
        try:
            mic_source = sr.Microphone()
        finally:
            sys.stderr = original_stderr

    with mic_source as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=3)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.WaitTimeoutError:
            return "TIMEOUT" 
        except sr.UnknownValueError:
            with lock:
                if CURRENT_MODE == "voice":
                    pass
            return None
        except sr.RequestError:
            speak("Sorry, my speech service is down.")
            return None

# --- ALSA Error Suppression ---
try:
    ERROR_HANDLER_FUNC = CFUNCTYPE(None, c_char_p, c_int, c_char_p, c_int, c_char_p)
    def py_error_handler(filename, line, function, err, fmt):
        pass 
    c_error_handler = ERROR_HANDLER_FUNC(py_error_handler)
    asound = cdll.LoadLibrary('libasound.so.2')
    asound.snd_lib_error_set_handler(c_error_handler)
except (OSError, AttributeError):
    asound = None 

# --- 4. Logic Functions ---
def greet_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12: speak("Good morning!")
    elif 12 <= hour < 18: speak("Good afternoon!")
    else: speak("Good evening!") 
    speak("I am online and ready.")

def update_attendance_url(script_path, new_url):
    try:
        with open(script_path, 'r') as file:
            lines = file.readlines()
        with open(script_path, 'w') as file:
            url_updated = False
            for line in lines:
                if line.strip().startswith("ATTENDANCE_URL ="):
                    file.write(f'ATTENDANCE_URL = "{new_url}"\n')
                    url_updated = True
                else:
                    file.write(line)
        return (True, "URL updated.") if url_updated else (False, "Variable not found.")
    except Exception as e:
        return False, f"Error: {str(e)}"

def process_command(command):
    cmd_lower = command.lower()

    if any(x in cmd_lower for x in ["hello", "hi", "konichiwa"]):
        speak("Hello! How can I help you?")
        return True

    sys_status = sys_tools.handle_system(command, speak)
    if sys_status == "STOP": return False
    if sys_status == "CONTINUE": return True

    if apps.handle_apps(command, speak) is True: return True

    if search.handle_search(command, speak) is True: return True

    if "attendance" in cmd_lower:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        attendance_path = os.path.join(script_dir, "scripts", "attendance_bot.py")

        match = re.search(r"(?:-l|--link)\s+(\S+)", command)
        if match:
            speak("Updating attendance link...")
            success, msg = update_attendance_url(attendance_path, match.group(1))
            speak(msg)
        else:
            speak("Running attendance script.")
            try:
                subprocess.run([sys.executable, attendance_path], check=True)
                speak("Attendance finished.")
            except Exception as e:
                speak("Error running attendance script.")
        return True

    if command:
        speak("I'm not sure how to do that yet.")
    
    return True

# --- 5. Main Loop ---
if __name__ == "__main__":
    greet_user()
    is_running = True
    
    # Notify user which mode was loaded
    if CURRENT_MODE == "text":
        print(">>> Restored previous TEXT Mode <<<")
    
    while is_running:
        command = None
        
        with lock:
            mode_snapshot = CURRENT_MODE

        if mode_snapshot == "voice":
            command = listen()
            if command == "TIMEOUT":
                print(".", end='', flush=True) 
                continue

        elif mode_snapshot == "text":
            try:
                command = input("Enter command: ")
                if command.strip():
                    readline.write_history_file(HISTORY_FILE)
            except EOFError:
                command = "goodbye"
            except KeyboardInterrupt:
                print("\n")
                continue
            
        if command:
            if command.lower() in ["listen", "voice mode"]:
                set_mode_voice()
                continue
            
            is_running = process_command(command)

    # --- Cleanup ---
    if asound:
        asound.snd_lib_error_set_handler(None)
    hotkey_listener.stop()
    
    try:
        readline.write_history_file(HISTORY_FILE)
    except IOError:
        pass
    
    # Ensure final state is saved on exit
    save_mode(CURRENT_MODE)
        
    print("Assistant shutting down.")