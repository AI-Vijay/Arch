import subprocess
import os

def open_app(command_list):
    """
    Helper to open applications with a clean environment.
    This fixes the 'symbol lookup error' / 'GLIBC_PRIVATE' crashes.
    """
    # 1. Copy the current environment variables
    safe_env = os.environ.copy()
    
    # 2. Remove LD_LIBRARY_PATH if it exists (This is the culprit!)
    if "LD_LIBRARY_PATH" in safe_env:
        del safe_env["LD_LIBRARY_PATH"]
        
    # 3. Use Popen instead of run so the assistant doesn't freeze waiting for the app to close
    #    We also hide stdout/stderr to keep your terminal clean
    subprocess.Popen(
        command_list, 
        env=safe_env, 
        stdout=subprocess.DEVNULL, 
        stderr=subprocess.DEVNULL
    )

def handle_apps(command, speak_func):
    """
    Checks if the command is for opening an app.
    Returns True if an app was opened, False otherwise.
    """
    cmd_lower = command.lower()

    # --- Firefox ---
    if "open firefox" in cmd_lower:
        speak_func("Opening Firefox.")
        open_app(["firefox"])
        return True

    # --- Brave Browser ---
    elif "open brave" in cmd_lower:
        speak_func("Opening Brave Browser.")
        try:
            open_app(["brave-browser"]) 
        except FileNotFoundError:
            speak_func("I could not find Brave Browser installed.")
        return True

    # --- Google Chrome ---
    elif "open chrome" in cmd_lower or "open google chrome" in cmd_lower:
        speak_func("Opening Google Chrome.")
        try:
            open_app(["google-chrome"])
        except FileNotFoundError:
            speak_func("I could not find Google Chrome installed.")
        return True

    # --- Terminal ---
    elif "open terminal" in cmd_lower:
        speak_func("Opening terminal.")
        # We explicitly use the sanitization helper here
        open_app(["gnome-terminal"])
        return True

    # --- File Manager ---
    elif "open files" in cmd_lower or "open file manager" in cmd_lower:
        speak_func("Opening your files.")
        open_app(["nautilus"])
        return True

    return False