import database # brings in our database.py module, so we can create tables and (soon) save/retrieve enquiries
import json #import json so as to make use of json module

#ensure the enquiries table exists before the program starts running
database.create_tables()

# prints welcome message and ask for users name
print("welcome to RoxieTech")
name = input("what is your name? ")
# uses formatted strings to customize greetings for the user
print(f"Welcome {name}")

#loads FAQ data from the faqs.json file
try:
    with open("faqs.json", "r") as file:
        faqs = json.load(file)
except FileNotFoundError:
    print("Error: faqs.json file is missing. Please make sure it exists.")
    faqs = {}
if faqs == {}:
    print("Warning: no FAQ data was found. The assistant won't be able to answer any questions yet.")
# defines a function get_answer and converts users questions to lower case
def get_answer(question):
    if question.lower() in faqs: # calls the function .lower to convert users text to lower case.
        return faqs[question.lower()]
    else:
        return "I don't have the question right now"
    
 # creates a while loop that keeps on running until user types quit.
while True:
    question = input("what is your enquiry? or type 'quit' to exist. ")
    # checks if users input is empty
    if question == "":
        print("Please type a question or type 'quit' to exit.")

    # checks if users typed "quit" to exit.                                                                                                                                                                                                                                                          
    
    elif question.lower() == "quit":
        print("Goodbye")
        # break stops the loop once user chooses to quit.
        break
    else:
        answer = get_answer(question) #calls the function get_answer
        if answer == "I don't have the question right now":
            print(answer)
            database.save_enquiry(name, question) # saved new enquiries to the database
            print("Your enquiry has been saved. We'll get back to you soon.")
        else:
            print(answer)
        

