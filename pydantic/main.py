from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import chat, students

app = FastAPI(title="Student and Chat API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router, tags=["Chat"])
app.include_router(students.router, tags=["Students"])


@app.get("/")
def home():
    return {"message": "Student and Chat API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}