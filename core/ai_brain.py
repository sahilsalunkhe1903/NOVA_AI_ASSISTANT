import datetime

def get_response(command):

    command = command.lower()

    if "hello" in command or "hi" in command:
        return "Hello! How can I help you?"

    elif "your name" in command:
        return "My name is NOVA. I am your AI Assistant."

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return "The current time is " + current_time

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        return "Today's date is " + today

    elif "how are you" in command:
        return "I am fine. Thank you!"

    else:
        return "Sorry, I don't know the answer yet."
