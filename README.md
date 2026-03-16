# Jarvis – Python Voice Assistant

Jarvis is a **Python-based voice assistant** inspired by Iron Man’s AI assistant.
It listens to voice commands and performs various tasks such as opening applications, searching the web, playing music, telling jokes, taking screenshots, and more.

This project demonstrates the use of **speech recognition, automation, and system control using Python**.

---

## Features

* 🎙️ Voice command recognition
* 🗣️ Text-to-speech responses
* 📂 Open and close applications (Notepad, Word, Excel, PowerPoint, VS Code, etc.)
* 🌐 Open websites like YouTube and Google
* 🔎 Search queries on Google and YouTube
* 🎵 Play music from local system
* 📸 Take screenshots and save them automatically
* 📷 Open and close webcam
* 📰 Fetch latest tech news
* 😂 Tell random jokes
* 🖥️ System control (shutdown, restart, sleep)
* 🔄 Switch between windows
* 🌍 Fetch public IP address

---

## Technologies Used

* **Python**
* Speech Recognition
* pyttsx3 (Text to Speech)
* OpenCV (Camera control)
* PyAutoGUI (Automation & screenshots)
* Wikipedia API
* Requests (for API calls)
* pywhatkit (YouTube automation)
* pyjokes

---

## Project Structure

```
jarvis/
│
├── jarvis.py
├── README.md
└── Screenshots/
    ├── priyansh.png
    └── none.png
```

---

## Installation

1. Clone the repository

```
git clone https://github.com/priyanshsinghgautam/jarvis.git
```

2. Navigate to the project directory

```
cd jarvis
```

3. Install required dependencies

```
pip install pyttsx3 SpeechRecognition pyautogui opencv-python requests wikipedia pywhatkit pyjokes pyaudio
```

---

## How to Run

Run the following command:

```
python jarvis.py
```

Jarvis will start listening for commands.

---

## Example Voice Commands

You can say commands like:

* "Open Notepad"
* "Open Google"
* "Play song on YouTube"
* "Tell me a joke"
* "Take a screenshot"
* "Open camera"
* "Tell me news"
* "What is my IP address"
* "Shutdown the system"

---

## Screenshots

Screenshots of the assistant working are available in the **Screenshots** folder.

---

## Author

**Priyansh Singh Gautam**
B.Tech Student | Java | SQL | Frontend Developer

GitHub:
https://github.com/priyanshsinghgautam

---

## Future Improvements

* Add GUI interface
* Improve speech accuracy
* Add more system automation commands
* Integrate AI chatbot features

---
