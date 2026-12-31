import json


class ChatBot:

    def __init__(self):
        self.responses = {
            "hello": "Hello! How can I help you?",
            "hi": "Hi there!",
            "how are you": "I'm doing great!",
            "bye": "Goodbye! Have a nice day!",
            "name": "I'm PythonBot."
        }

        self.chat_history = []

    def get_reply(self, message):
        message = message.lower().strip()

        for keyword, reply in self.responses.items():
            if keyword in message:
                return reply

        return "Sorry, I don't understand that."

    def add_message(self, user_message, bot_reply):
        self.chat_history.append({
            "user": user_message,
            "bot": bot_reply
        })

    import json

    def save_history(self):
         with open("chat_history.json", "w") as file:
            json.dump(self.chat_history, file, indent=4)

    def load_history(self):
         try:
             with open("chat_history.json", "r") as file:
                self.chat_history = json.load(file)
         except FileNotFoundError:
            self.chat_history = []        