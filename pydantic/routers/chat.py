from fastapi import APIRouter
from models.schemas import ChatRequest, ChatResponse
from chatbot import get_reply

router = APIRouter()

# Store separate histories for each session
chat_sessions = {}


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id
    message = request.message

    if session_id not in chat_sessions:
        chat_sessions[session_id] = []

    reply = get_reply(message)

    chat_sessions[session_id].append({
        "message": message,
        "reply": reply
    })

    return {
        "reply": reply,
        "history": chat_sessions[session_id]
    }


@router.get("/history/{session_id}")
def get_history(session_id: str):

    return {
        "session_id": session_id,
        "history": chat_sessions.get(session_id, [])
    }


@router.delete("/history/{session_id}")
def delete_history(session_id: str):

    if session_id in chat_sessions:
        del chat_sessions[session_id]
        return {"message": "Chat history deleted"}

    return {"message": "Session not found"}