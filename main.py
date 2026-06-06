# =========================================================
# JARVIS ULTRA AI - FINAL VERSION
# CREATED BY ADII
# =========================================================

import customtkinter as ctk
import tkinter as tk
import speech_recognition as sr
import datetime
import threading
import webbrowser
import os
from gtts import gTTS
import pygame
import time
import random
import requests
import json
from textblob import TextBlob
import wikipedia 
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

# =========================================================
# MEMORY
# =========================================================
MEMORY_FILE = "memory.json"

def load_memory():

    if os.path.exists(MEMORY_FILE):

        try:

            with open(MEMORY_FILE, "r") as file:

                return json.load(file)

        except:

            return {}

    return {}

def save_memory(memory):

    with open(MEMORY_FILE, "w") as file:

        json.dump(memory, file, indent=4)

def remember(key, value):

    memory = load_memory()

    memory[key] = value

    save_memory(memory)

def recall(key):

    memory = load_memory()

    return memory.get(key, "I do not remember sir")

# =========================================================
# AUDIO
# =========================================================
pygame.mixer.init()

# =========================================================
# THEME
# =========================================================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================================================
# WINDOW
# =========================================================
app = ctk.CTk()

app.geometry("1100x920")

app.title("JARVIS ULTRA AI")

app.configure(fg_color="black")

# =========================================================
# TITLE
# =========================================================
title = ctk.CTkLabel(
    app,
    text="JARVIS ULTRA AI",
    font=("Arial", 42, "bold"),
    text_color="cyan"
)
title.pack(pady=10)

creator = ctk.CTkLabel(
    app,
    text="Created By Adii",
    font=("Arial", 18),
    text_color="gray"
)
creator.pack()

# =========================================================
# FACE
# =========================================================
canvas = tk.Canvas(
    app,
    width=420,
    height=340,
    bg="black",
    highlightthickness=0
)
canvas.pack()

ring1 = canvas.create_oval(
    40, 20, 380, 320,
    outline="cyan",
    width=4
)

ring2 = canvas.create_oval(
    70, 50, 350, 290,
    outline="#00ffff",
    width=3
)

ring3 = canvas.create_oval(
    100, 80, 320, 260,
    outline="#0080ff",
    width=2
)

left_eye = canvas.create_oval(
    135, 130, 175, 170,
    fill="cyan",
    outline="cyan"
)

right_eye = canvas.create_oval(
    245, 130, 285, 170,
    fill="cyan",
    outline="cyan"
)

mouth = canvas.create_arc(
    160, 180, 260, 250,
    start=200,
    extent=140,
    style="arc",
    outline="cyan",
    width=4
)

# =========================================================
# STATUS
# =========================================================
status_label = ctk.CTkLabel(
    app,
    text="Status : Idle",
    font=("Arial", 22),
    text_color="white"
)
status_label.pack(pady=5)

# =========================================================
# CHAT BOX
# =========================================================
chat_box = ctk.CTkTextbox(
    app,
    width=920,
    height=270,
    font=("Consolas", 15),
    corner_radius=20
)
chat_box.pack(pady=10)

chat_box.insert("end", "JARVIS ULTRA AI INITIALIZED...\n\n")

chat_box.configure(state="disabled")

# =========================================================
# INPUT
# =========================================================
input_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)
input_frame.pack(pady=10)

user_input = ctk.CTkEntry(
    input_frame,
    width=700,
    height=48,
    font=("Arial", 16),
    placeholder_text="Type your message..."
)
user_input.grid(row=0, column=0, padx=10)

# =========================================================
# SHOW TEXT
# =========================================================
def show_text(text):

    chat_box.configure(state="normal")

    chat_box.insert("end", text + "\n")

    chat_box.see("end")

    chat_box.configure(state="disabled")

# =========================================================
# AUTO CORRECT
# =========================================================
def autocorrect_text(text):

    try:

        corrected = str(TextBlob(text).correct())

        return corrected.lower()

    except:

        return text.lower()

# =========================================================
# FACE ANIMATION
# =========================================================
def animate_face(mode):

    if mode == "idle":

        canvas.itemconfig(ring1, outline="cyan")

        canvas.itemconfig(left_eye, fill="cyan")
        canvas.itemconfig(right_eye, fill="cyan")

        status_label.configure(text="Status : Idle")

    elif mode == "listening":

        canvas.itemconfig(ring1, outline="yellow")

        canvas.itemconfig(left_eye, fill="yellow")
        canvas.itemconfig(right_eye, fill="yellow")

        status_label.configure(text="Status : Listening")

    elif mode == "speaking":

        canvas.itemconfig(ring1, outline="red")

        canvas.itemconfig(left_eye, fill="red")
        canvas.itemconfig(right_eye, fill="red")

        status_label.configure(text="Status : Speaking")

# =========================================================
# BLINK
# =========================================================
def blink():

    while True:

        canvas.coords(left_eye, 135, 150, 175, 152)
        canvas.coords(right_eye, 245, 150, 285, 152)

        app.update()

        time.sleep(0.15)

        canvas.coords(left_eye, 135, 130, 175, 170)
        canvas.coords(right_eye, 245, 130, 285, 170)

        app.update()

        time.sleep(4)

# =========================================================
# SPEAK
# =========================================================
speak_lock = threading.Lock()

def speak(text):

    def run_speech():

        with speak_lock:

            animate_face("speaking")

            show_text("Jarvis : " + text)

            try:

                filename = "voice.mp3"

                try:
                    pygame.mixer.music.stop()
                    pygame.mixer.quit()
                except:
                    pass

                if os.path.exists(filename):

                    try:
                        os.remove(filename)
                    except:
                        pass

                tts = gTTS(
                    text=text,
                    lang="en"
                )

                tts.save(filename)

                pygame.mixer.init()

                pygame.mixer.music.load(filename)

                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():

                    time.sleep(0.1)

                pygame.mixer.music.stop()

                pygame.mixer.quit()

            except Exception as e:

                print("VOICE ERROR :", e)

            animate_face("idle")

    threading.Thread(
        target=run_speech,
        daemon=True
    ).start()

# =========================================================
# JOKES
# =========================================================
jokes = [

    "Programmer ki life aur Maggi dono do minute me kharab ho jati hai.",

    "Life browser jaisi hai tabs zyada kholo to hang.",

    "Assignment aur tension dono deadline pe aate hain."

]

# =========================================================
# GREETING
# =========================================================
def wish_me():

    hour = int(datetime.datetime.now().hour)

    if hour < 12:

        speak("Good Morning Sir")

    elif hour < 18:

        speak("Good Afternoon Sir")

    else:

        speak("Good Evening Sir")

    speak("Jarvis Ultra AI is online and ready")

# =========================================================
# WEATHER FUNCTION
# =========================================================
import requests

def get_weather(city):

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url, timeout=5)
        data = response.json()

        # safer check (OpenWeather sometimes returns string code)
        if str(data.get("cod")) == "200":

            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]

            speak(
                f"The weather in {city} is {description}. "
                f"Temperature is {temp} degree Celsius "
                f"and humidity is {humidity} percent."
            )

        else:
            # better error handling
            msg = data.get("message", "City not found")
            print("API ERROR:", msg)
            speak("City not found sir")

    except requests.exceptions.RequestException as e:
        print("WEATHER REQUEST ERROR:", e)
        speak("Network problem sir, unable to fetch weather")

    except Exception as e:
        print("WEATHER ERROR:", e)
        speak("Something went wrong while fetching weather")

# =========================================================
# COMMANDS
# =========================================================
def process_command(command):

    command = autocorrect_text(command)

    # HELLO
    if "hello" in command or "hi" in command:

        speak("Hello Sir")

    # TIME
    elif "time" in command:

        now = datetime.datetime.now().strftime("%I:%M %p")

        speak(f"Current time is {now}")

    # DATE
    elif "date" in command:

        today = datetime.datetime.now().strftime("%d %B %Y")

        speak(f"Today's date is {today}")

    # WEATHER
    elif "weather" in command:

        city = ""

        try:
            # extract city from command
            if "in" in command:
                city = command.split("in")[-1].strip()

            elif "of" in command:
                city = command.split("of")[-1].strip()

            # agar city nahi mila
            if city == "":
                speak("Please tell me the city name sir")
                city = take_command().lower()

            # final safety check
            if city:
                city = city.strip()
                get_weather(city)
            else:
                speak("City not recognized sir")

        except Exception as e:
            print("WEATHER COMMAND ERROR:", e)
            speak("Something went wrong while getting weather")

    # YOUTUBE
    elif "youtube" in command:

        speak("Opening YouTube")

        webbrowser.open("https://youtube.com")

    # GOOGLE
    elif "google" in command:

        speak("Opening Google")

        webbrowser.open("https://google.com")
    
    # WIKIPEDIA
    elif "wikipedia" in command:

        try:

            topic = command.replace("wikipedia", "").strip()

            speak(f"Searching Wikipedia for {topic}")

            result = wikipedia.summary(topic, sentences=2)

            show_text("Wikipedia : " + result)

            speak(result)

        except Exception as e:

            print("WIKIPEDIA ERROR :", e)

            speak("Sorry sir I could not find anything on Wikipedia")

    # SEARCH
    elif "search" in command:

        query = command.replace("search", "").strip()

        speak(f"Searching {query}")

        webbrowser.open(
            f"https://google.com/search?q={query}"
        )

    # JOKE
    elif "joke" in command:

        speak(random.choice(jokes))

    # MEMORY
    elif "my name is" in command:

        name = command.replace("my name is", "").strip()

        remember("name", name)

        speak(f"Nice to meet you {name}")

    elif "what is my name" in command:

        name = recall("name")

        speak(f"Your name is {name}")

    # APPS
    elif "open notepad" in command:

        speak("Opening Notepad")

        os.system("notepad")

    elif "open calculator" in command:

        speak("Opening Calculator")

        os.system("calc")

    # STOP
    elif "stop" in command or "exit" in command:

        speak("Jarvis stopped")

    else:

        speak("I am listening sir")

# =========================================================
# SEND MESSAGE
# =========================================================
def send_message():

    command = user_input.get().strip()

    if command == "":
        return

    user_input.delete(0, "end")

    show_text("You : " + command)

    process_command(command)

# =========================================================
# ENTER KEY
# =========================================================
user_input.bind(
    "<Return>",
    lambda event: send_message()
)

# =========================================================
# TAKE COMMAND
# =========================================================
def take_command():

    listener = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            animate_face("listening")

            show_text("Listening...")

            listener.adjust_for_ambient_noise(source)

            audio = listener.listen(source)

            command = listener.recognize_google(
                audio,
                language='en-IN'
            )

            return command.lower()

    except:

        return ""

# =========================================================
# LOOP
# =========================================================
running = False

def jarvis_loop():

    global running

    while running:

        command = take_command()

        if command == "":
            continue

        show_text("You : " + command)

        process_command(command)

# =========================================================
# START
# =========================================================
def start_jarvis():

    global running

    if not running:

        running = True

        threading.Thread(
            target=jarvis_loop,
            daemon=True
        ).start()

        threading.Thread(
            target=wish_me,
            daemon=True
        ).start()

# =========================================================
# STOP
# =========================================================
def stop_jarvis():

    global running

    running = False

    speak("Jarvis stopped")

# =========================================================
# BUTTONS
# =========================================================
button_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)
button_frame.pack(pady=15)

start_btn = ctk.CTkButton(
    button_frame,
    text="START",
    width=160,
    height=50,
    fg_color="green",
    font=("Arial", 16, "bold"),
    command=start_jarvis
)
start_btn.grid(row=0, column=0, padx=12)

stop_btn = ctk.CTkButton(
    button_frame,
    text="STOP",
    width=160,
    height=50,
    fg_color="orange",
    font=("Arial", 16, "bold"),
    command=stop_jarvis
)
stop_btn.grid(row=0, column=1, padx=12)

exit_btn = ctk.CTkButton(
    button_frame,
    text="EXIT",
    width=160,
    height=50,
    fg_color="red",
    font=("Arial", 16, "bold"),
    command=app.destroy
)
exit_btn.grid(row=0, column=2, padx=12)

send_btn = ctk.CTkButton(
    input_frame,
    text="SEND",
    width=120,
    height=48,
    fg_color="cyan",
    text_color="black",
    font=("Arial", 15, "bold"),
    command=send_message
)
send_btn.grid(row=0, column=1)

# =========================================================
# START BLINK
# =========================================================
threading.Thread(
    target=blink,
    daemon=True
).start()

# =========================================================
# RUN
# =========================================================
app.mainloop()