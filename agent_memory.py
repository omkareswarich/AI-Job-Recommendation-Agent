# Stores the conversation history
conversation_history = []

# Adds a user message to memory
def add_user_message(message):
    conversation_history.append({
        "role": "user",
        "content": message
    })

# Adds an assistant message to memory
def add_assistant_message(message):
    conversation_history.append({
        "role": "assistant",
        "content": message
    })

# Testing the memory module
if __name__ == "__main__":

    add_user_message("My name is Sakhi.")
    add_assistant_message("Hello Sakhi!")

    add_user_message("I know Python, Java and SQL.")

    print("Conversation Memory:")
    print(conversation_history)