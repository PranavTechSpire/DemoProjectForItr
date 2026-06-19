import webbrowser
import datetime
import speech_recognition as sr


def jarvis():
    print("Hello !!! I am Jarvis...")
    print("Available commands...")
    print("1. google")
    print("2.youtube")
    print("3.time")
    print("4. exit")

    while True:
        command = input("\n Enter the command: ").lower()

        if command == "google":
            print("Opening google...")
            webbrowser.open("https://www.google.com")
        
        elif(command == "exit"):
            break
        else:
            print("Command Not found")


jarvis()