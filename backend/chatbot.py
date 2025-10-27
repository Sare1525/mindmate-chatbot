def generate_reply(message):
    message = message.lower()
    if "sad" in message or "depressed" in message:
        return "I'm here for you. Would you like to talk to a counselor?"
    elif "happy" in message:
        return "That's wonderful! Keep smiling 😊"
    else:
        return "Tell me more about how you're feeling."