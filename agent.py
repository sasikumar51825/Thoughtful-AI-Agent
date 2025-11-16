import json

# Load dataset
with open("data.json") as f:
    data = json.load(f)

def find_answer(user_input):
    user_input_lower = user_input.lower()
    for qa in data["questions"]:
        if qa["question"].lower() in user_input_lower or user_input_lower in qa["question"].lower():
            return qa["answer"]
    return "Sorry, I don't have a predefined answer for that. But I can help with general questions about Thoughtful AI."

def main():
    print("Welcome to Thoughtful AI Customer Support Agent!")
    print("Ask me anything about Thoughtful AI's agents or type 'exit' to quit.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Agent: Goodbye! Have a great day!")
            break
        answer = find_answer(user_input)
        print("Agent:", answer, "\n")

if __name__ == "__main__":
    main()
