# School Enquiry Assistant

A small web app that answers common questions from parents and students, and saves the questions it can't answer so staff can follow up.

I built it to learn Python and backend development by solving a real problem. Schools, and many small businesses, get the same enquiries over and over, and this shows how that repetitive work can be automated.

## What it does

- Answers known questions from a list of FAQs (`faqs.json`)
- When it doesn't know the answer, it asks for the person's name and saves the enquiry
- A password-protected admin page lists all saved enquiries and lets staff mark them as resolved
- Empty questions and names are rejected, both in the browser and on the server
- Resolving an enquiry that doesn't exist returns a 404 error
- A command-line version is also included (`main.py`)

## Screenshots

**Asking a question**

![Question page](screenshots/01-question-page.png)

**Unknown question: the enquiry form appears**

![Enquiry form](screenshots/02-enquiry-form.png)

**Admin login**

![Admin login](screenshots/03-admin-login.png)

**Admin page**

![Admin page](screenshots/04-admin-page.png)

**Tests passing (part 1)**

![Tests passing, part 1](screenshots/05-tests-passing-1.png)

**Tests passing (part 2)**

![Tests passing, part 2](screenshots/06-tests-passing-2.png)

## Built with

- Python
- FastAPI (the API)
- SQLite (the database)
- HTML and JavaScript (the web pages)
- pytest (the tests)

## How to run it

1. Clone this repository.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows (Git Bash):**
   ```bash
   source .venv/Scripts/activate
   ```

   **Windows (PowerShell):**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **Mac or Linux:**
   ```bash
   source .venv/bin/activate
   ```

3. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Set the admin username and password. They are read from environment variables, so no password is stored in the code.

   **Windows PowerShell:**
   ```powershell
   $env:ADMIN_USERNAME = "admin"
   $env:ADMIN_PASSWORD = "choose-your-own-password"
   ```

   **Git Bash, Mac or Linux:**
   ```bash
   export ADMIN_USERNAME=admin
   export ADMIN_PASSWORD=choose-your-own-password
   ```

5. Start the server:

   ```bash
   uvicorn api:app --reload
   ```

6. Open these in your browser:
   - Ask a question: `http://127.0.0.1:8000/app`
   - Admin page: `http://127.0.0.1:8000/admin`

To use the command-line version instead, run:

```bash
python main.py
```

## Admin login

The admin page and the routes behind it use HTTP Basic authentication. The browser asks for the username and password, and the server checks them against the environment variables. If the variables aren't set, the admin area stays locked.

**Protected routes:**
- `/admin`
- `GET /enquiries`
- `PATCH /enquiries/{id}`

**Public routes:**
- `/app`
- `/ask`
- `POST /enquiries`

This allows parents to ask questions and submit enquiries without logging in, while restricting access to saved enquiries and admin actions.

## API endpoints

| Method | Path | Login needed | What it does |
|---|---|---|---|
| GET | `/ask?question=...` | No | Returns an answer, or a fallback message if the question is unknown |
| POST | `/enquiries` | No | Saves an enquiry (name and question) |
| GET | `/enquiries` | Yes | Lists all saved enquiries |
| PATCH | `/enquiries/{id}` | Yes | Marks an enquiry as resolved, or returns 404 if it doesn't exist |

## Running the tests

Run the tests with:

```bash
pytest -v
```

There are 9 tests. They cover known and unknown questions, rejecting empty enquiries, the 404 response for a missing enquiry, and admin login scenarios (no password, wrong password, and correct password). Tests use a temporary database and a test password, so they never touch real data.

## Adding or changing FAQs

Edit `faqs.json`. Each question is a key in lowercase, and the answer is its value. Matching is exact, apart from upper and lower case.

## Known limitations

- There is one shared admin password, with no separate accounts or roles.
- Basic authentication is only safe over HTTPS, so a deployed version would need HTTPS.
- There is no logout button and no limit on wrong password attempts.
- Questions must match an FAQ exactly, so slightly different wording gets the fallback answer.
- The page text is written for a school, so using it for another kind of business means editing the text as well as the FAQs.

## Roadmap

### Short term
- Replace the shared password with individual admin accounts and hashed passwords.
- Deploy it online with HTTPS.

### Long term
- Adapt the same approach for small businesses, so they can automate their own repetitive customer enquiries.
- Grow it into a wider school management platform, potentially starting with an online admissions application feature.

The admissions feature could eventually allow parents or guardians to discover participating schools, complete and submit applications for their children, upload required documents, and track application progress. Schools would be able to review and manage those applications.

This is a future direction, not a feature currently implemented in the project.

## Project structure

```text
school-enquiry-assistant/
├── api.py          # The FastAPI app and its endpoints
├── database.py     # The SQLite functions
├── main.py         # The command-line version
├── faqs.json       # The questions and answers
├── frontend/       # The web pages (index.html, admin.html)
├── tests/          # The tests
├── docs/           # My notes on HTTP fundamentals
├── screenshots/   # Screenshots of the app and tests
└── pytest.ini      # pytest settings
```