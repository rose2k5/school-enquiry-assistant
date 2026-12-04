# School Enquiry Assistant

A small web application that answers common questions from parents and students, and saves the questions it can't answer so school staff can follow up.

I built it to learn Python and backend development by solving a real problem. Schools, and many small businesses, receive the same enquiries repeatedly, and this project demonstrates how some of that repetitive work can be automated.

## What it does

- Answers known questions from a list of FAQs (`faqs.json`).
- When it doesn't know an answer, it asks for the person's name and saves the enquiry.
- Provides an admin page where staff can view saved enquiries and mark them as resolved.
- Rejects empty questions and names, both in the browser and on the server.
- Includes a command-line version (`main.py`).

## Built with

- Python
- FastAPI
- SQLite
- HTML and JavaScript
- pytest

## How to run it

1. Clone the repository.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the environment:

   **Windows (Git Bash):**
   ```bash
   source .venv/Scripts/activate
   ```

   **Windows (PowerShell):**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**
   ```bash
   source .venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   uvicorn api:app --reload
   ```

6. Open the application in your browser:
   - User page: `http://127.0.0.1:8000/app`
   - Admin page: `http://127.0.0.1:8000/admin`
   - API documentation: `http://127.0.0.1:8000/docs`

To run the command-line version:

```bash
python main.py
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/ask?question=...` | Returns an answer or a fallback response. |
| POST | `/enquiries` | Saves an enquiry. |
| GET | `/enquiries` | Lists saved enquiries. |
| PATCH | `/enquiries/{id}` | Marks an enquiry as resolved. |

## Running tests

Run the tests with:

```bash
pytest -v
```

The current tests cover:
- Questions with known answers.
- Questions without known answers.
- Rejection of enquiries with empty required fields.

Tests use a temporary database so they don't interfere with the application's stored data.

## Adding or changing FAQs

You can add or update questions and answers in `faqs.json`.

Questions are matched without considering letter case, but the wording must match the stored question.

## Known limitations

- The admin page does not yet have login protection.
- Marking a nonexistent enquiry as resolved still reports success.
- The assistant relies on exact question matching, so differently worded questions may receive the fallback response.
- The page content is currently written for a school and would need adjustments for another type of business.

## Future improvements

### Short-term
- Add admin login and access protection.
- Return an appropriate error when someone tries to resolve an enquiry that does not exist.
- Improve how the assistant recognises differently worded questions.

### Long-term vision

The School Enquiry Assistant could eventually become part of a broader school platform.

One possible expansion is an **online school admission application system** where parents or guardians can:

- Discover participating schools.
- View admission requirements.
- Complete admission application forms online.
- Submit children's details and required documents.
- Track the progress of their applications.

Schools would be able to receive, review and manage applications through the platform.

This is a future direction, not a feature currently implemented in this project.

## Project structure

```text
school-enquiry-assistant/
├── api.py
├── database.py
├── main.py
├── faqs.json
├── frontend/
│   ├── index.html
│   └── admin.html
├── tests/
├── docs/
│   └── http-fundamentals.md
├── pytest.ini
├── requirements.txt
└── README.md
```

## What I am learning

Through this project, I am practising Python, API development, database operations, input validation, testing and building software around a real-world problem.