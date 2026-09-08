print("welcome to RoxieTech")
name = input("what is your name? ")
faqs = {
    "what time does school open": "The school opens at 8:00 AM.",
    "what time does school close": "The school closes at 3:00 PM."
}
print(f"Welcome {name}")
while True:
    question = input("what is your enquiry? or type 'quit' to exit. ")
    if question.lower() == "quit":
        print("Goodbye")
        break
    elif question.lower() in faqs:
        print(faqs[question.lower()])
    else:
        print("Sorry I don't have the question right now, any other question?")

