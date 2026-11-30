from chatbot import ChatBot
from student_manager import StudentManager

bot = ChatBot()
student_manager = StudentManager()


def save_bot_response(reply):
    bot.history.append({
        "bot": reply,
        "timestamp": bot.get_timestamp()
    })
    bot.save_history()


def handle_student_request(message):

    text = message.lower().strip()

    # Show all students
    if any(phrase in text for phrase in [
        "show students", "show me students",
        "list students", "all students",
        "student details", "student records"
    ]):
        return student_manager.show_students()

    # Find topper
    elif "topper" in text or "highest marks" in text:
        return student_manager.find_topper()

    # Find lowest scorer
    elif "lowest marks" in text or "lowest scorer" in text:
        return student_manager.find_lowest()

    # Calculate average
    elif "average" in text or "class average" in text:
        return student_manager.calculate_average()

    # Search for a student
    elif text.startswith("search student "):
        name = text.replace("search student ", "", 1).strip()
        return student_manager.search_student(name)

    elif text.startswith("find student "):
        name = text.replace("find student ", "", 1).strip()
        return student_manager.search_student(name)

    # Individual student report
    elif text.startswith("report for "):
        name = text.replace("report for ", "", 1).strip()
        return student_manager.student_report(name)

    # Department filter
    elif text.startswith("students in "):
        department = text.replace("students in ", "", 1).strip()
        return student_manager.department_students(department)

    return None


print(f"\nWelcome to {bot.name}!")
print("How may I assist you today?")
print("Type 'help' to learn about available features.")

while True:

    message = input("\nYou: ").strip()

    if not message:
        print("Please enter a message.")
        continue

    command = message.lower()

    # Exit
    if command in ["exit", "quit", "bye", "goodbye"]:
        bot.add_message(message)
        reply = bot.get_reply(message)
        print(f"\n{bot.name}: {reply}")
        break

    # View history
    elif command in [
        "history", "show history",
        "show chat history", "view conversation"
    ]:
        bot.show_history()
        continue

    # Clear history
    elif command in ["clear history", "clear chat history", "delete history"]:

        confirm = input(
            "Are you sure you want to clear chat history? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            bot.clear_history()
        else:
            print("Chat history has been retained.")

        continue

    # Student-related requests
    result = handle_student_request(message)

    if result is not None:
        bot.add_message(message)
        save_bot_response(result)
        print(f"\n{bot.name}: {result}")
        continue

    # General conversation
    bot.add_message(message)
    reply = bot.get_reply(message)
    print(f"\n{bot.name}: {reply}")
