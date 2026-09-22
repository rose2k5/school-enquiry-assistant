# School Enquiry Assistant
School Enquiry Assistant is an automated system designed to help schools handle common enquiries from parents to students. I'm building this as a practical way to learn Python and software engineering by solving real problems. The bigger idea is that the same approach can eventually be adapted to small and large businesses, as well as other organizations, to automate repetitive enquiries and simple business processes.

## Features (so far)
- takes user input, 
- answers known questions,
- handles unknown ones, 
- Saves unanswered enquiries to a SQLite database
- Basic admin view to see all saved enquiries (type "admin")
- loops until user quits.

## Admin Access (temporary)
Type "admin" at the enquiry prompt to view all saved enquiries (name, question, status, date). This is a basic, temporary mechanism for the command-line version. Proper authentication (a real login system) will be added once the project has a web interface.

## How to Run
1. Clone this repository
2. Run `python3 main.py`
3. Follow the prompts

## Status
This project is a work in progress, built while learning Python. More features (database storage, an API, a web frontend, and AI) are planned.