def simple_chatbot():
    print("Chatbot: Hello! I am a simple rule-based AI. (Type 'exit' or 'bye' to quit)")
    print("-" * 50)

    while True:
        # Get input from the user and convert to lowercase for easier matching
        user_input = input("You: ").strip().lower()

        # Rule 1: Handle exit commands
        if user_input in ['exit', 'bye', 'quit']:
            print("Chatbot: Goodbye! Have a great day!")
            break  # This breaks the continuous loop and ends the program

        # Rule 2: Handle greetings
        elif user_input in ['hello', 'hi', 'hey', 'sup']:
            print("Chatbot: Hello there! How can I help you today?")

        # Rule 3: Handle predefined questions
        elif 'how are you' in user_input:
            print("Chatbot: I'm just a bunch of if-else statements, but I'm functioning perfectly!")

        elif 'your name' in user_input:
            print("Chatbot: My friends call me Rule-Bot. Because... well, I follow rules.")

        elif 'weather' in user_input:
            print("Chatbot: I don't have access to live data, but I hope it's sunny where you are!")

        # Rule 4: Fallback for unhandled inputs
        else:
            print("Chatbot: I'm sorry, I don't understand that command. Try asking 'How are you?' or say 'Hi'.")
            
        print("-" * 50)

# Run the chatbot
if __name__ == "__main__":
    simple_chatbot()