from fastapi.testclient import TestClient
import api

client = TestClient(api.app)

def test_known_question_returns_answer():
    response = client.get("/ask", params={"question": "what time does school open"})
    assert response.status_code == 200
    assert response.json()["answer"] == "The school opens at 8:00 AM."

def test_unknown_question_returns_fallback():
    # A question that is not in faqs.json should get the fallback message.
    response = client.get("/ask", params={"question": "what is the meaning of life"})

    assert response.status_code == 200
    # This exact string is also what index.html checks to decide
    # whether to open the enquiry form, so the two must stay in sync.
    assert response.json()["answer"] == "I don't have the question right now"