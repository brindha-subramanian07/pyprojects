import json
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


class ChatBot:

    def __init__(self):
        self.name = os.getenv("BOT_NAME", "ChatBot")
        self.history = []
        self.filename = "chat_history.json"
        self.load_history()

    # Get current date and time
    def get_timestamp(self):
        return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Add user message
    def add_message(self, message):
        self.history.append({
            "user": message,
            "timestamp": self.get_timestamp()
        })

        self.save_history()

    # Generate bot response
    def get_reply(self, message):

        message = message.strip().lower()
        words = message.split()

        # Greetings
        if any(word in words for word in ["hi", "hello", "hey"]):
            reply = f"Hello! I'm {self.name}. How may I assist you today?"

        elif "good morning" in message:
            reply = "Good morning! How can I help you today?"

        elif "good afternoon" in message:
            reply = "Good afternoon! How may I assist you?"

        elif "good evening" in message:
            reply = "Good evening! What can I help you with?"

        # Chatbot introduction
        elif "your name" in message or "who are you" in message:
            reply = (
                f"I'm {self.name}, your personal student assistant. "
                "I'm here to help you with information and student records."
            )

        elif "what can you do" in message:
            reply = (
                "I can assist you with student information, "
                "academic statistics, marks analysis and general conversations."
            )

        # General conversation
        elif "how are you" in message:
            reply = (
                "I'm functioning well, thank you for asking. "
                "How may I assist you?"
            )

        elif "thank you" in message or "thanks" in words:
            reply = "You're welcome. I'm happy to help."

        elif "sorry" in words:
            reply = "That's perfectly fine. How can I assist you further?"

        elif "help" in words:
            reply = (
                "Certainly. I can help with student records, "
                "academic information and general queries."
            )

        # Student-related conversations
        elif any(phrase in message for phrase in [
            "show me students",
            "student details",
            "list students",
            "all students",
            "student records"
        ]):
            reply = "Certainly. I'll retrieve the student records for you."

        elif "topper" in message or "highest marks" in message:
            reply = "I'll identify the student with the highest marks."

        elif "average marks" in message or "class average" in message:
            reply = "I'll calculate the average marks of the students."

        # Farewell
        elif any(word in words for word in ["bye", "goodbye"]):
            reply = "Goodbye. Thank you for using StudyBuddy."

        else:
            reply = (
                "I'm sorry, I couldn't understand your request. "
                "Could you please rephrase it?"
            )

        # Save bot response
        self.history.append({
            "bot": reply,
            "timestamp": self.get_timestamp()
        })

        self.save_history()

        return reply

    # Save history to JSON
    def save_history(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

    # Load previous history
    def load_history(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

                if not isinstance(data, list):
                    raise ValueError("Invalid history format")

                # Validate each history entry
                if not all(isinstance(item, dict) for item in data):
                    raise ValueError("Invalid history entries")

                self.history = data
                print("Previous chat history loaded successfully.")

        except FileNotFoundError:
            self.history = []
            print("No previous chat history found.")

        except (json.JSONDecodeError, ValueError):
            self.history = []
            print("Invalid chat history. Starting a new conversation.")

    # Display previous conversations
    def show_history(self):

        if not self.history:
            print("\nNo chat history available.")
            return

        print("\n========== CHAT HISTORY ==========")

        for item in self.history:

            timestamp = item.get("timestamp", "Time unavailable")

            if "user" in item:
                print(f"\n[{timestamp}]")
                print(f"You: {item['user']}")

            elif "bot" in item:
                print(f"[{timestamp}]")
                print(f"{self.name}: {item['bot']}")

        print("\n==================================")

    # Clear chat history
    def clear_history(self):

        self.history = []
        self.save_history()

        print("\nChat history cleared successfully.")
