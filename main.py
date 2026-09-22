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
    faqs = {} # fallback so the rest of the program doesn't crash
if faqs == {}:
    print("Warning: no FAQ data was found. The assistant won't be able to answer any questions yet.")
## looks up a matching answer for the user's question, or returns a fallback
def get_answer(question):
    if question.lower() in faqs: # calls the function .lower to convert users text to lower case.
        return faqs[question.lower()]
    else:
        return "I don't have the question right now"
    
 # creates a while loop that keeps asking for enquries until user types quit.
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
    # TEMPORARY: basic admin access via keyword, will be replaced with proper authentication once the web interface is built
    elif question.lower() == "admin":
        enquiries = database.get_all_enquiries()# retrieves all saved enquiries from the database 
        # loop through each saved enquiry and print its details
        for row in enquiries:
            print(f"ID: {row[0]}")
            print(f"Name: {row[1]}")
            print(f"Question: {row[2]}")
            print(f"Status: {row[3]}")
            print(f"Date: {row[4]}")
            print("----")
            resolve_id = input("Enter the ID of an enquiry to mark as resolved, or press Enter to skip: ")
            if resolve_id != "":
                try:
                    database.update_status(int(resolve_id), "Resolved")
                    print("Enquiry marked as resolved.")
                except ValueError:
                    print("That wasn't a valid ID number, skipping.")
    else:
        answer = get_answer(question) #calls the function get_answer
        if answer == "I don't have the question right now":
            print(answer)
            database.save_enquiry(name, question) # saved new enquiries to the database
            print("Your enquiry has been saved. We'll get back to you soon.")
        else:
            print(answer)

