import datetime

def handle_system(command, speak_func):
    """
    Checks for system commands (Time, Exit).
    Returns:
    - "STOP": If the user wants to shut down.
    - "CONTINUE": If a command was executed (like checking time).
    - "PASS": If no command matched.
    """
    cmd_lower = command.lower()

    # --- Time Check ---
    if "what time is it" in cmd_lower:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak_func(f"The current time is {now}.")
        return "CONTINUE"

    # ... inside handle_system function ...

    # --- NEW: Help Command ---
    if "help" in cmd_lower or "show commands" in cmd_lower:
        speak_func("Opening command list.")
        # This opens the markdown file in a text editor (like gedit or nano)
        # We use 'cat' to print it to the terminal if you prefer, 
        # but opening it in a viewer is often better.
        import os
        
        # Method 1: Print to terminal (Simple)
        file_path = os.path.expanduser("~/Arch/COMMANDS.md")
        try:
            with open(file_path, "r") as f:
                print("\n" + f.read() + "\n")
        except FileNotFoundError:
            speak_func("I couldn't find the commands file.")
            
        return "CONTINUE"

    
    # --- Exit Commands ---
    # Checks for any of the exit phrases
    if any(phrase in cmd_lower for phrase in ["goodbye", "shut down", "go to sleep", "code 0"]):
        speak_func("Goodbye!")
        return "STOP"
    
    

    return "PASS"