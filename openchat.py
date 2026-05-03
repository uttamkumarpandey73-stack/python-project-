print("Welcome to Simple Chat!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Chatbot: Goodbye! ")
        break

    if "hello" in user.lower():
        print("Chatbot: Hello! How can I help you?")
    elif "how are you" in user.lower():
        print("Chatbot: I'm good! Thanks for asking.")
    elif "name" in user.lower():
        print("Chatbot: I am your Python Chatbot.")
    else:
        print("Chatbot: Sorry, I don't understand that yet.")