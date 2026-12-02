
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db


# Create a separate test database
SQLALCHEMY_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


# Override the database dependency
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# Pytest fixture
@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


# TEST 1: Create student
def test_create_student(client):
    response = client.post(
        "/students",
        json={
            "name": "Brindha",
            "age": 19,
            "department": "AIML"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Brindha"


# TEST 2: Get all students
def test_get_students(client):
    client.post(
        "/students",
        json={
            "name": "Brindha",
            "age": 19,
            "department": "AIML"
        }
    )

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) == 1


# TEST 3: Get student by ID
def test_get_student_by_id(client):
    create_response = client.post(
        "/students",
        json={
            "name": "Divya",
            "age": 20,
            "department": "CSE"
        }
    )

    student_id = create_response.json()["id"]

    response = client.get(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Divya"


# TEST 4: Update student
def test_update_student(client):
    create_response = client.post(
        "/students",
        json={
            "name": "Brindha",
            "age": 19,
            "department": "AIML"
        }
    )

    student_id = create_response.json()["id"]

    response = client.put(
        f"/students/{student_id}",
        json={
            "name": "Brindha S",
            "age": 20,
            "department": "AI"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Brindha S"


# TEST 5: Delete student
def test_delete_student(client):
    create_response = client.post(
        "/students",
        json={
            "name": "Jayasree",
            "age": 19,
            "department": "ECE"
        }
    )

    student_id = create_response.json()["id"]

    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Student deleted successfully"


# TEST 6: Student not found (404)
def test_student_not_found(client):
    response = client.get("/students/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found"


# TEST 7: Validation error (422)
def test_student_validation_error(client):
    response = client.post(
        "/students",
        json={
            "name": "Brindha",
            "department": "AIML"
        }
    )

    assert response.status_code == 422


# TEST 8: Store chat message
def test_create_message(client):
    response = client.post(
        "/messages",
        json={
            "user_message": "Hello",
            "bot_reply": "Hello! How can I help you?"
        }
    )

    assert response.status_code == 200
    assert response.json()["user_message"] == "Hello"


# TEST 9: Retrieve chat messages
def test_get_messages(client):
    client.post(
        "/messages",
        json={
            "user_message": "Hello",
            "bot_reply": "Hi there!"
        }
    )

    response = client.get("/messages")

    assert response.status_code == 200
    assert len(response.json()) == 1
