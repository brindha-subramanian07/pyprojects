def get_reply(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"

    elif "python" in message:
        return "Python is a beginner-friendly programming language."

    elif "fastapi" in message:
        return "FastAPI is a Python framework for building APIs."

    elif "bye" in message:
        return "Goodbye! Have a great day."

    else:
        return "I'm here to help. Could you explain that a little more?"