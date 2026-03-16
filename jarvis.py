import sys
import pyautogui
import pyttsx3
import speech_recognition as sr
import datetime
import cv2
import os
import random
import requests
from requests import get  # for ip address
import wikipedia  # for getting content from wikipedia
import pywhatkit as kit  # for search specific task
import pyjokes
import time
import threading
import webbrowser

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)

# Global flag to control camera thread
camera_running = False
camera_thread = None

# Text to Speech
def speak(audio):
    try:
        engine.say(audio)
        print(audio)
        engine.runAndWait()
    except Exception as e:
        print(f"Voice Error: {e}")

# To Convert voice into text
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)  # Only once
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"user said: {query}")
    except sr.WaitTimeoutError:
        print("Listening timed out, no speech detected")
        return "none"
    except Exception:
        speak("Say that again please...")
        return "none"
    return query



# To wish
def wish():
    hour = int(datetime.datetime.now().hour)
    tt = time.strftime("%I:%M %p")

    if hour >= 0 and hour <= 12:
        speak(f"Good Morning Sir, its {tt}")
    elif hour > 12 and hour < 18:
        speak(f"Good Afternoon sir, its {tt}")
    else:
        speak(f"Good Evening sir, its {tt}")
    speak("I am Jarvis sir. Please tell me how can I help you")


# for news updates
def news():
    main_url = 'https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=07a8ecac1b044bbe8c8d1b4340634f97'
    main_page = requests.get(main_url).json()
    articles = main_page.get("articles", [])

    if not articles:
        speak("Sorry sir, I couldn't fetch the news at the moment.")
        return

    head = [ar.get("title", "No Title") for ar in articles]
    day = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]

    for i in range(min(len(head), len(day))):
        speak(f"Today's {day[i]} news is: {head[i]}")

# Camera thread function
def run_camera():
    global camera_running
    camera_running = True
    cap = cv2.VideoCapture(0)
    while camera_running:
        ret, img = cap.read()
        if not ret:
            break
        cv2.imshow("webcam", img)
        if cv2.getWindowProperty("webcam", 0) < 0:
            break
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
    camera_running = False

wiki_search_pending = False #added

# Function to stop camera
def stop_camera():
    global camera_running
    if camera_running:
        camera_running = False
        speak("Camera closed successfully")
    else:
        speak("Camera is not running")


# Function to close all apps defined in the list
def close_all_apps():
    apps_to_close = [
        "notepad.exe",
        "msword.exe",
        "powerpnt.exe",
        "excel.exe",
        "chrome.exe",
        "msedge.exe",
        "acrord32.exe",   # Adobe Reader executable
        "Code.exe",       # VS Code executable (check your actual exe name)
        "cmd.exe",
        # add more if needed
    ]
    for app in apps_to_close:
        os.system(f"taskkill /f /im {app}")
    speak("All applications have been closed.")


if __name__ == "__main__":
    wish()
    while True:
        query = takecommand().lower()

        # Logic building for tasks
        if "open notepad" in query:
            npath = "C:\\Windows\\notepad.exe"
            os.startfile(npath)

        elif "close notepad" in query:
            speak("okay sir, closing notepad")
            os.system("taskkill /f /im notepad.exe")

        elif 'hi' in query or 'hello' in query:
            speak('Hello sir, how may I help you?')

        elif 'jarvis' in query:
            speak("Yes, Sir")

        elif 'thank u' in query or 'thank' in query:
            speak('No problem sir')

        elif "open ms word" in query:
            wordpath = "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Word.lnk"
            os.startfile(wordpath)

        elif "close ms word" in query:
            speak("okay sir, closing msword")
            os.system("taskkill /f /im winword.exe")

        elif "open powerpoint" in query:
            pptpath = "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\PowerPoint.lnk"
            os.startfile(pptpath)

        elif "close powerpoint" in query:
            speak("Okay sir, closing PowerPoint")
            os.system("taskkill /f /im powerpnt.exe")    


        elif "open excel" in query:
            excelpath = "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Excel.lnk"
            os.startfile(excelpath)

        elif "close excel" in query:
            speak("okay sir, closing excel")
            os.system("taskkill /f /im excel.exe")


        elif "open microsoft edge" in query:
            edgepath = "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Microsoft Edge.lnk"
            os.startfile(edgepath)

        elif "close microsoft edge" in query:
            speak("okay sir, closing microsoft edge")
            os.system("taskkill /f /im msedge.exe")

        elif "open vs code" in query:
            vscodepath = "C:\\Users\\priya\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(vscodepath)

        elif "close vs code" in query:
            speak("okay sir, closing vs code")
            os.system("taskkill /f /im Code.exe")

        elif "open cmd" in query or "open command promp" in query:
            speak("Opening Command Prompt")
            os.system("start cmd")

        elif "close cmd" in query or "close command promp" in query:
            speak("okay sir, closing command prompt")
            os.system("taskkill /f /im cmd.exe")

        elif "open camera" in query:
            if not camera_running:
                speak("Opening camera")
                camera_thread = threading.Thread(target=run_camera)
                camera_thread.start()
            else:
                speak("Camera is already running")

        elif "close camera" in query:
            stop_camera()

        elif "close all applications" in query:
            close_all_apps()

        elif "play music" in query:
            music_dir = os.path.expanduser("~/Music")
            valid_extensions = (".mp3", ".wav", ".aac", ".flac", ".m4a")
            # Filter only audio files
            songs = [song for song in os.listdir(music_dir) if song.lower().endswith(valid_extensions)]
            if songs:   
                rd = random.choice(songs)
                song_path = os.path.join(music_dir, rd)
                os.startfile(song_path)
                speak(f"Playing {rd}")
            else:
                speak("Sorry sir, I couldn't find any music files in your Music folder.")


        elif "ip address" in query:
            try:
                ip = get("https://api.ipify.org").text
                speak(f"Your IP address is {ip}")
            except Exception as e:
                speak("Sorry sir, I couldn't fetch the IP address.")
                print(f"IP error: {e}")

        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")

        elif "open youtube search" in query:
            speak("Sir, What should I search on Youtube")
            ycm = takecommand().lower()
            webbrowser.open(f"https://www.youtube.com/results?search_query={ycm}")

        elif "open google" in query:
            speak("Sir, What should I search on google")
            cm = takecommand().lower()
            webbrowser.open(f"https://www.google.com/search?q={cm}")

        elif "play song on youtube" in query or "":
            speak("Which song should I play?")
            song = takecommand().lower()
            kit.playonyt(song)

        elif "tell me a joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)

        elif "shut down the system" in query or 'shut down system' in query:
            os.system("shutdown /s /t 5")

        elif "restart the system" in query or 'restart system' in query:
            os.system("shutdown /r /t 5")

        elif "sleep the system" in query or 'sleep system' in query:
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        elif "switch the window" in query or "switch window" in query:
            pyautogui.keyDown("alt")
            pyautogui.press("tab")
            time.sleep(1)
            pyautogui.keyUp("alt")

        elif "tell me news" in query:
            speak("please wait sir , fetching the latest news")
            news()

        elif "take a screenshot" in query:
            speak("Sir, Please tell me the name for this Screenshot file")
            name = takecommand().lower()
            speak("Sir, please hold the screen for few seconds, I am taking screenshot")
            time.sleep(3)
            screenshot_folder = "Screenshots"
            if not os.path.exists(screenshot_folder):
                os.makedirs(screenshot_folder)
            img = pyautogui.screenshot()
            img.save(os.path.join(screenshot_folder, f"{name}.png"))
            speak("I am done sir, the screenshot has been saved in the Screenshots folder.")

        elif "none" in query:
            continue

        elif "exit" in query or "no" in query:
            speak("Thanks for using me sir, Have a Good Day.")
            sys.exit()

        else:
            speak("Sorry sir, I didn't understand that command.")
            continue
