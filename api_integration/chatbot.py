
class ChatBot:

    def __init__(self):
        self.chat_history = []

    # Store user messages
    def add_message(self, message):
        self.chat_history.append({
            "role": "user",
            "message": message
        })

    # Generate chatbot response
    def get_reply(self, message):

        message = message.lower().strip()

        if any(word in message for word in ["hello", "hi", "hey"]):
            reply = "Hello! Welcome back. How can I help you today?"

        elif "your name" in message:
            reply = "I'm StudyBuddy, your student assistant."

        elif "how are you" in message:
            reply = "I'm doing well! What would you like to work on today?"

        elif "student" in message:
            reply = "I can help you with student information and academic questions."

        elif "python" in message:
            reply = "Python is a versatile programming language. What would you like to learn about it?"

        elif "thank" in message:
            reply = "You're welcome! Happy to help."

        elif any(word in message for word in ["bye", "goodbye"]):
            reply = "Goodbye! Have a productive day."

        else:
            reply = "I understand. Could you explain a little more so I can help you better?"

        self.chat_history.append({
            "role": "bot",
            "message": reply
        })

        return reply
