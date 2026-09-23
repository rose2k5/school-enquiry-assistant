from fastapi import FastAPI # this is the framework that turns our Python code into a web API
from pydantic import BaseModel
import database  # database functions, will use this soon for saving enquiries
import json 

app = FastAPI() # creates the actual API, everything below builds onto this
class Enquiry(BaseModel):
    name: str
    question: str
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