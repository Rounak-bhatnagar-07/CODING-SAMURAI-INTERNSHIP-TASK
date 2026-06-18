print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("🤖 Chatbot: Hi! How are you?")

    elif user == "how are you":
        print("🤖 Chatbot: I'm doing great!")

    elif user == "your name":
        print("🤖 Chatbot: I am a Rule-Based Chatbot.")

    elif user == "help":
        print("🤖 Chatbot: You can say hello, ask my name, or ask how I am.")

    elif user == "bye":
        print("🤖 Chatbot: Goodbye!")
        break

    else:
        print("🤖 Chatbot: Sorry, I don't understand.")