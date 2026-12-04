from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException, Depends  # Depends lets a route require a check before it runs
from pydantic import BaseModel, field_validator
import database  # database functions, will use this soon for saving enquiries
import json 
import os        # reads the admin username and password from environment variables
import secrets   # compares passwords safely
from fastapi.security import HTTPBasic, HTTPBasicCredentials  # the browser's built-in login box

app = FastAPI() # creates the actual API, everything below builds onto this
database.create_tables()
class Enquiry(BaseModel):
    name: str
    question: str

    # this check runs on both name and question before the data is accepted
    @field_validator("name", "question")
    @classmethod
    def must_not_be_blank(cls, value):
        # remove spaces at the start and end
        value = value.strip()
        # nothing left means the user sent an empty value
        if value == "":
            raise ValueError("must not be empty")
        # return the cleaned text so the database saves the trimmed version
        return value
# load the FAQs once when the server starts up, no need to keep re-reading the file
with open("faqs.json", "r") as file:

# same function from the command-line version, checks if the question has a known answer

    faqs = json.load(file)
def get_answer(question):
    if question.lower() in faqs:
        return faqs[question.lower()]
    else:
        return "I don't have the question right now"

security = HTTPBasic()

def require_admin(credentials: HTTPBasicCredentials = Depends(security)):
    # read the real username and password from the environment, not from the code
    username = os.environ.get("ADMIN_USERNAME")
    password = os.environ.get("ADMIN_PASSWORD")

    # compare_digest checks without leaking timing clues, bytes avoids errors on odd characters
    user_ok = username is not None and secrets.compare_digest(
        credentials.username.encode(), username.encode())
    pass_ok = password is not None and secrets.compare_digest(
        credentials.password.encode(), password.encode())

    # if the variables aren't set, or either value is wrong, the door stays shut
    if not (user_ok and pass_ok):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},  # makes the browser show its login box
        )

# just a simple check to confirm the server is actually up and running
@app.get("/")
def home():
    return {"message": "School Enquiry Assistant API is running"}
# the real endpoint, someone sends a question through the URL, gets back an answer
@app.get("/ask")
def ask(question: str):
    answer = get_answer(question)
    return {"answer":answer}

@app.post("/enquiries") #handles POST requests to/enquires
def create_enquiry(enquiry: Enquiry):
    database.save_enquiry(enquiry.name, enquiry.question)
    return {"message":"Enquiry saved sucessfully"}

@app.get("/enquiries", dependencies=[Depends(require_admin)])
def get_enquiries():
    rows = database.get_all_enquiries()
    result = []
    for row in rows:
         result.append({
                "id": row[0],
                "name": row[1],
                "question": row[2],
                "status": row[3],
                "created_at":row[4]           })
    return {"enquiries": result}

# marks one enquiry as resolved, the id comes from the URL path (e.g. /enquiries/2)
@app.patch("/enquiries/{enquiry_id}", dependencies=[Depends(require_admin)])
def resolve_enquiry(enquiry_id: int):  # int means FastAPI only accepts a whole number here
    found = database.update_status(enquiry_id, "Resolved")  # change that enquiry's status, found is True or False
    # new: if no enquiry had that id, tell the client it doesn't exist
    if not found:
        raise HTTPException(status_code=404, detail="Enquiry not found")
    return {"message": "Enquiry marked as resolved"}  # confirm to the client that it worked

# serves the web page so the browser and the API share the same address
@app.get("/app")
def serve_page():
    return FileResponse("frontend/index.html")
# serves the admin page
@app.get("/admin", dependencies=[Depends(require_admin)])
def serve_admin():
    return FileResponse("frontend/admin.html")