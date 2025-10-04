import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibary
import time
import datetime
import pyautogui


recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet():
    hours=datetime.datetime.now().hour
    if 5 <= hours < 12:
        speak("Good moring boss zulqarnain!! ")
    elif 13 <= hours < 18:
        speak("Good afternoon boss zulqarnain!! ")
    else:
        speak("Good night boss zulqarnain!! ")        
   

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")

    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open github" in c:
        webbrowser.open("https://github.com")

    elif "take screenshot" in c:
        pyautogui.screenshot("sreen.png")
        print("sreenshot taken!!")    

    elif c.startswith("play"):
        try:
            song = c.replace("play", "").strip()
            if song in musicLibary.music:
                link = musicLibary.music[song]
                speak(f"Playing {song}")
                webbrowser.open(link)
            else:
                speak(f"Sorry, I couldn’t find {song} in your music library.")
        except Exception as e:
            speak("Something went wrong while trying to play the song.")
            print("Error:", e)

    elif c.startswith("volume"):
        try:
            vol=c.replace("volume","").strip()
            if "volume up" in c:
                speak("Increasing volume")
                pyautogui.press("volumeup")    # Increase volume
            elif "volume down" in c:
                speak("Decreasing volume")
                pyautogui.press("volumedown")    # down volume
            elif "volume mute" in c or "mute" in c:
                speak("mute the volume")
                pyautogui.press("volumemute")  # Mute sound
            else:
                speak(f"Sorry")    

        except Exception as e:
            speak("Something went wrong")
            print("Error:", e)

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    greet()
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("\nListening for wake word 'Jarvis'...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)

            word = recognizer.recognize_google(audio).lower()
            print(f"You said: {word}")

            if "jarvis" in word:
                speak("Yes boss, I am listening.")
                with sr.Microphone() as source:
                    print("Jarvis active, listening for command...")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio)
                    print(f"Command: {command}")
                    processCommand(command)

        except sr.WaitTimeoutError:
            pass  # No speech detected within timeout
        except sr.UnknownValueError:
            print("Didn't catch that, please try again.")
        except sr.RequestError:
            speak("Network error. Please check your internet connection.")
        except Exception as e:
            print("Error:", e)
            time.sleep(1)
