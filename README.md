# Simple Python Voice Assistant

This is a simple, J.A.R.V.I.S.-style voice assistant built with Python for Ubuntu. It can greet you on startup and open applications based on voice commands.

## Features

* Greets the user based on the time of day (Good morning, etc.).
* Listens for voice commands using your microphone.
* Opens applications like Firefox, the terminal, and your file manager.
* Can be shut down with a voice command (e.g., "goodbye" or "code 123").

## Built With

* [Python 3](https://www.python.org/)
* [SpeechRecognition](https://pypi.org/project/SpeechRecognition/)
* [pyttsx3](https://pypi.org/project/pyttsx3/)

## Installation

To run this project on your own Ubuntu machine, follow these steps.

1.  **Clone the repository (or download the files):**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
    cd YOUR_REPO_NAME
    ```

2.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    ```

3.  **Activate the environment:**
    ```bash
    source venv/bin/activate
    ```

4.  **Install the required packages:**
    ```bash
    pip install pyttsx3 SpeechRecognition pyaudio
    ```

## Usage

With your virtual environment active, simply run the script:

```bash
python3 jarvis.py

