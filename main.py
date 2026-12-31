from chatbot import ChatBot

bot = ChatBot()
bot.load_history()
print("Previous messages:", len(bot.chat_history))

print("PythonBot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ")

    reply = bot.get_reply(user_input)

    print("PythonBot:", reply)

    bot.add_message(user_input, reply)
    bot.save_history()

    if user_input.lower().strip() == "bye":
        break