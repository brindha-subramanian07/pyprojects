
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

from chatbot import ChatBot

# Create FastAPI application
app = FastAPI(
    title="Student Management API",
    description="Student details and StudyBuddy chatbot",
    version="1.0"
)

# Load CSV dataset
df = pd.read_csv("clean.csv")

# Initialize chatbot
bot = ChatBot()


# 1. GET - Health Check
@app.get("/health")
def health():
    return {
        "status": "Running",
        "message": "Student Management API is working!"
    }


# 2. GET - Get Student by ID
@app.get("/students/{id}")
def get_student(id: int):

    if id < 1 or id > len(df):
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student = df.iloc[id - 1]

    return {
        "id": id,
        "name": student["name"],
        "age": int(student["age"]),
        "marks": int(student["marks"]),
        "dept": student["dept"],
        "sex": student["sex"]
    }


# 3. GET - Get Students by Department
@app.get("/students")
def get_students(dept: str):

    students = df[
        df["dept"].str.upper() == dept.upper()
    ]

    return students.to_dict(orient="records")


# 4. POST - Chat Request Model
class ChatRequest(BaseModel):
    message: str


# 5. POST - StudyBuddy Chatbot
@app.post("/chat")
def chat(request: ChatRequest):

    bot.add_message(request.message)

    reply = bot.get_reply(request.message)

    return {
        "user_message": request.message,
        "bot_reply": reply
    }
