import speech_recognition as sr
import pandas as pd
from datetime import datetime

# Load student list
students = ["Ali", "Ahmed", "Faizan", "Usman"]

def mark_attendance(name):
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    data = {
        "Name": [name],
        "Date": [date],
        "Time": [time],
        "Status": ["Present"]
    }

    df = pd.DataFrame(data)

    try:
        old_df = pd.read_csv("attendance.csv")
        new_df = pd.concat([old_df, df], ignore_index=True)
        new_df.to_csv("attendance.csv", index=False)
    except:
        df.to_csv("attendance.csv", index=False)

    print(f"{name} marked present")

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak your name...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)

        for student in students:
            if student.lower() in text.lower():
                mark_attendance(student)
                return

        print("Student not found")

    except Exception as e:
        print("Error:", e)

listen()