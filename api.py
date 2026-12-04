from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException  # FastAPI turns our Python code into a web API, HTTPException lets us send error responses like 404
from pydantic import BaseModel, field_validator
import database  # database functions, will use this soon for saving enquiries
import json 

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

@app.get("/enquiries")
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
@app.patch("/enquiries/{enquiry_id}")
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
@app.get("/admin")
def serve_admin():
    return FileResponse("frontend/admin.html")