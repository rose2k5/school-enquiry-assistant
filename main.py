print("welcome to RoxieTech")
name = input("what is your name? ")

print(f"Welcome {name}")
faqs = {
    "what time does school open": "The school opens at 8:00 AM.",
    "what time does school close": "The school closes at 3:00 PM."
}
def get_answer(question):
    if question.lower() in faqs:
        return faqs[question.lower()]
    else:
        return "I don't have the question right now"
while True:
    question = input("what is your enquiry? or type 'quit' to exist. ")
    if question == "":
        print("Please type a question or type 'quit' to exit.")
    elif question.lower() == "quit":
        print("Goodbye")
        break
    else:
        print(get_answer(question))

