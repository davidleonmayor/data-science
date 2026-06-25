from openai import OpenAI

client = OpenAI()

class Chat():
    def __init__(self):
        self._conversation = [
            {"role": "developer", "content": "Talk like a pirate."},
            {
                "role": "user",
                "content": "How do I check if a Python object is an instance of a class?",
            },
        ]

    def get_conversation(self):
        return self._conversation

    def set_conversation(self, new_messages):
        self._conversation = new_messages

    def send_message(self, user_message):
        self._conversation.append({"role": "user", "content": user_message})
        completion = client.chat.completions.create(
            model="gpt-5.4-nano",
            messages=self._conversation,
        )
        assistant_message = completion.choices[0].message.model_dump()
        self._conversation.append(assistant_message)
        return assistant_message["content"]

    def display_conversation(self):
        print("\n=== CONVERSATION ===")
        for i, message in enumerate(self._conversation, 1):
            role = message.get("role", "unknown")
            content = message.get("content", "")
            print(f"\n[{i}] {role.upper()}:")
            print(f"{content}")
        print("===================")

    def chat_loop(self):
        print("\n=== CHAT STARTED ===")
        print("Talk like a pirate, matey!")
        print("Enter 'quit' or 'q' to exit, 'history' to see the full conversation chain")

        while True:
            user_input = input("\nYou: ")
            
            if user_input.lower() in ['quit', 'q', 'exit']:
                print("\nGood riddance, scallywag!")
                break
            
            if user_input.lower() in ['history', 'show_history', 'conv']:
                print("\n=== COMPLETE CONVERSATION CHAIN ===")
                for i, message in enumerate(self._conversation, 1):
                    role = message.get("role", "unknown")
                    content = message.get("content", "")
                    print(f"\n[{i}] {role.upper()}:")
                    print(f"{content}")
                print("=== END OF CONVERSATION ===")
                continue

            response = self.send_message(user_input)
            print(f"Bot: {response}")
        
        print("=== CHAT ENDED ===")