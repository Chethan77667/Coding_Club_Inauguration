# main Bujji-Voice Assistant Project.
from csv import excel

import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
from plyer import notification
import pyautogui
import wikipedia


engine = pyttsx3.init()
voices = engine.getProperty('voices')  #getting all voices
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()



r = sr.Recognizer()


# Reading Microphone as source
# listening the speech and store in audio_text variable
def command():
    r = sr.Recognizer()

    # Reading Microphone as source
    # listening the speech and store in audio_text variable
    with sr.Microphone() as source:
        print("Talk")
        audio_text = r.listen(source)
        print("Time over, thanks")

        try:

            request = r.recognize_google(audio_text)
            return request
        except Exception as e:
            # speak("Sorry, I did not get that")

            print("Exception Occurd", e)


def main_process():
    while True:

        req = command()
        if req == None:
            continue
        else:
            try:
                req = req.lower()
                print(req)
                speak(req)
                if "hello" in req:
                    speak("hey!! whats upp dude")
                elif "open web" in req:
                    speak("opening web...")
                    webbrowser.open("https://plantdonation.onrender.com")
                elif "say time" in req:
                    time = datetime.datetime.now().strftime('%H:%M:%S')
                    speak("current time is " + str(time))
                elif "say date" in req:
                    date = datetime.datetime.now().strftime('%d-%m-%y')
                    speak("current date is" + str(date))
                elif "new task " in req:
                    task = req.replace("new task ", " ")
                    task = task.strip()
                    if task != " ":
                        speak("task is adding " + task)
                        with open("tudu.txt", 'a') as file:
                            file.write(task + "\n")
                elif "say task" in req:
                    with open("tudu.txt", "r") as file:
                        speak("today we have to do" + file.read())
                elif "show task" in req:
                    with open("tudu.txt", "r") as file:
                        works = file.read()
                        notification.notify(
                            title="Todays Works",
                            message=works
                        )
                elif "open" in req:
                    cmd = req.replace("open", "")
                    if cmd != "":
                        pyautogui.press("super")
                        pyautogui.typewrite(cmd)
                        pyautogui.FAILSAFE = False
                        pyautogui.sleep(3)
                        pyautogui.press("enter")
                elif "delete task" in req:
                    task_to_remove = req.replace("delete task", "").strip()

                    if task_to_remove != "":
                        with open("tudu.txt", "r") as file:
                            tasks = file.readlines()

                        # Remove the task if it exists
                        tasks = [task.strip() for task in tasks if task.strip() != task_to_remove]

                        # Write updated tasks back to the file
                        with open("tudu.txt", "w") as file:
                            for task in tasks:
                                file.write(task + "\n")

                        speak(f'Task "{task_to_remove}" removed successfully!')
                elif "take screenshot" in req:

                    # Take a screenshot
                    screenshot = pyautogui.screenshot()

                    # Save the screenshot
                    screenshot.save("C:/Users/Lenovo/Pictures/screenshot/screenshot.png")
                    screenshot.show()  # Opens the screenshot (optional)
                    speak("Screenshot taken and saved successfully!")
                elif "search wikipedia" in req:
                    query = req.replace("search wikipedia about", "")
                    sum = wikipedia.summary(query, sentences=2)
                    print(sum)
                    speak(sum)
                elif "search google about" in req:
                    query = req.replace("search google about", "")
                    webbrowser.open(f"https://www.google.com/search?q={query}")

            except Exception as e:
                print("Exception @ Main process", e)





main_process()
