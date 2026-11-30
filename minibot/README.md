# Student Assistant ChatBot 🤖

A beginner-friendly Python mini project that demonstrates Object-Oriented Programming, file handling, JSON data storage, CSV processing, and environment variables.

## 📌 Features

- ChatBot class with `add_message()` and `get_reply()` methods.
- Saves chat history in a JSON file.
- Loads previous chat history automatically.
- Handles missing chat history files.
- Reads student information from a CSV file.
- Displays student details and average marks.
- Stores chatbot configuration using a `.env` file.

## 🛠️ Technologies Used

- Python
- JSON
- CSV
- Python-dotenv
- Object-Oriented Programming

## 📂 Project Structure

```text
student-assistant-chatbot/
│
├── main.py
├── chatbot.py
├── students.csv
├── chat_history.json
├── .env
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/student-assistant-chatbot.git
```

**2. Navigate to the project folder**

```bash
cd student-assistant-chatbot
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file:

```env
BOT_NAME=StudyBuddy
```

**5. Run the application**

```bash
python main.py
```

## 💬 Sample Interaction

```text
Welcome to StudyBuddy!

You: Hi
StudyBuddy: Hello! I am StudyBuddy.

You: How are you
StudyBuddy: I am doing great! How can I help you?

You: exit
Chat ended!
```

## 📚 Concepts Practiced

- Classes and Objects
- Methods and Constructors
- JSON Serialization and Deserialization
- CSV File Processing
- Exception Handling
- Environment Variables
- File Handling

## 🚀 Future Improvements

- Add more chatbot responses.
- Display the highest-scoring student.
- Add a command to view previous conversations.
- Implement an AI-powered chatbot using an API.

## 👩‍💻 Author

**Brindha S.**

GitHub: [brindha-subramanian07](https://github.com/brindha-subramanian07)

---

⭐ If you find this project useful, consider giving it a star!