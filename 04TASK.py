print("Chatbot: Hello! I am your simple chatbot.")
print("Type 'exit' to end the chat.\n")

while True:
    user = input("You: ").lower()

    if user == "exit":
        print("Chatbot: Goodbye! Have a nice day 😊")
        break

    elif user == "hello" or user == "hi":
        print("Chatbot: Hello! How can I help you?")

    elif user == "how are you":
        print("Chatbot: I am fine. Thanks for asking!")

    elif user == "your name":
        print("Chatbot: I am a Python chatbot created by you.")

    elif user == "help":
        print("Chatbot: You can greet me or ask simple questions.")

    elif user == "bye":
        print("Chatbot: Bye! Take care.")
        break

    else:
        print("Chatbot: Sorry, I don't understand that.")