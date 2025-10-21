from responses import get_response

def chatbot():
    print("🤖 Welcome to ABC College Information Chatbot!")
    print("Type 'exit' to end the chat.")
    print("-" * 50)

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Thank you for chatting! Have a great day 😊")
            break

        response = get_response(user_input)
        print("Chatbot:", response)
        print()

if __name__ == "__main__":
    chatbot()
