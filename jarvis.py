#!/usr/bin/env python3

import speech_recognition as sr
import pyttsx3
import subprocess
import datetime
import time

# --- 1. Initialization ---

# Initialize the recognizer
recognizer = sr.Recognizer()

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# --- 2. Core Functions (Speak and Listen) ---

def speak(text):
    """Function to make the assistant speak."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    """Function to listen for a voice command."""
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        # Use Google's speech recognition
        command = recognizer.recognize_google(audio).lower()
        print(f"You said: {command}")
        return command
    except sr.UnknownValueError:
        # This error means the recognizer couldn't understand the audio
        print("Sorry, I did not understand that.")
        return None
    except sr.RequestError:
        # This error means there's a problem with the API (e.g., no internet)
        speak("Sorry, my speech service is down.")
        return None

# --- 3. Assistant Logic Functions ---

def greet_user():
    """Greets the user based on the time of day."""
    hour = datetime.datetime.now().hour
    
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
        
    speak("I am online and ready.")

def process_command(command):
    """Analyzes the command and performs an action."""
    
    # --- Basic Interaction ---
    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")

    # --- Open Applications ---
    elif "open firefox" in command:
        speak("Opening Firefox.")
        subprocess.run(["firefox"])

    elif "open terminal" in command:
        speak("Opening terminal.")
        # 'gnome-terminal' is the default for Ubuntu. 
        # You might need to change this if you use a different terminal (e.g., 'konsole' for KDE).
        subprocess.run(["gnome-terminal"])

    elif "open files" in command or "open file manager" in command:
        speak("Opening your files.")
        subprocess.run(["nautilus"]) # Nautilus is the default Ubuntu file manager

    # --- System Commands ---
    elif "what time is it" in command:
        now = datetime.datetime.now().strftime("%I:%M %p") # e.g., "05:30 PM"
        speak(f"The current time is {now}.")

    # --- Exit Command (This line is modified) ---
    elif "goodbye" in command or "shut down" in command or "go to sleep" in command or "abort" in command:
        speak("Goodbye!")
        return False # This will signal the main loop to exit
        
    else:
        # This is the "catch-all" if no other command matches
        if command: # Only respond if listen() returned a valid command
            speak("I'm not sure how to do that yet.")

    return True # Signal to continue listening

# --- 4. Main Execution Loop ---

if __name__ == "__main__":
    greet_user()
    
    # Loop to continuously listen for commands
    is_running = True
    while is_running:
        command = listen()
        if command:
            is_running = process_command(command)
            time.sleep(1) # A small pause after a command