def simple_chatbot():
    print("Welcome to Chatbot!")
    
    name = input("Enter Your Name: ")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print(f"Bot: Hi {name}! Have a good day")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "what do you do":
            print("Bot: I design websites.")
        elif user_input == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I didn't understand that.")

simple_chatbot()
