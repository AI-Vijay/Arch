import webbrowser

def handle_search(command, speak_func):
    """
    Handles Google searches.
    Command: "Google [something]"
    """
    cmd_lower = command.lower()

    if "google" in cmd_lower:
        # Remove the word 'google' to get the actual query
        search_query = cmd_lower.replace("google", "").strip()
        
        if search_query:
            speak_func(f"Searching Google for {search_query}.")
            url = f"https://www.google.com/search?q={search_query}"
            webbrowser.open(url)
        else:
            speak_func("What would you like me to search for?")
        
        return True

    return False