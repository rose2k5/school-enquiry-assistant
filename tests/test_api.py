import pytest
from fastapi.testclient import TestClient
import api
import database

# the test said it would call my API without starting the server
client = TestClient(api.app)


# pytest said it would run this before every test
# it told the app to use a temporary database, so my real data stays safe
@pytest.fixture(autouse=True)
def temp_database(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_NAME", str(tmp_path / "test.db"))
    database.create_tables()

# runs before every test
# sets a fake admin username and password, only while the test runs
@pytest.fixture(autouse=True)
def admin_credentials(monkeypatch):
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD", "test-password")

def test_known_question_returns_answer():
    # the user asked what time school opens
    response = client.get("/ask", params={"question": "what time does school open"})
    # the API said the request worked
    assert response.status_code == 200
    # the API told the user that school opens at 8:00 AM
    assert response.json()["answer"] == "The school opens at 8:00 AM."


def test_unknown_question_returns_fallback():
    # the user asked about the meaning of life
    response = client.get("/ask", params={"question": "what is the meaning of life"})
    # the API said the request worked
    assert response.status_code == 200
    # the API told the user that it didn't have the question
    assert response.json()["answer"] == "I don't have the question right now"
def test_empty_enquiry_is_rejected():
    # the user sent an empty name and an empty question
    response = client.post("/enquiries", json={"name": "", "question": ""})
    # the API should have refused it (422 means "invalid data")
    assert response.status_code == 422
    # and it should have saved nothing
    assert database.get_all_enquiries() == []

def test_resolving_missing_enquiry_returns_404():
    # the admin tried to resolve an enquiry that doesn't exist
    response = client.patch("/enquiries/9999", auth=("admin", "test-password"))
    # the API should have said it was not found
    assert response.status_code == 404

def test_admin_page_requires_login():
    # someone opened the admin page without a password
    response = client.get("/admin")
    # the API should have said they were not logged in
    assert response.status_code == 401


def test_listing_enquiries_requires_login():
    # someone asked for the list of enquiries without a password
    response = client.get("/enquiries")
    assert response.status_code == 401


def test_resolving_requires_login():
    # someone tried to resolve an enquiry without a password
    response = client.patch("/enquiries/1")
    assert response.status_code == 401


def test_wrong_password_is_rejected():
    # someone logged in with the right username but the wrong password
    response = client.get("/enquiries", auth=("admin", "wrong"))
    assert response.status_code == 401


def test_correct_password_is_accepted():
    # the admin logged in with the right username and password
    response = client.get("/enquiries", auth=("admin", "test-password"))
    # the API should have let them in
    assert response.status_code == 200