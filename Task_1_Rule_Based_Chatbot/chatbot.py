
print("================================")
print("       WELCOME TO CHATBOT       ")
print("================================")
print("Type 'bye' to exit the chatbot.")

while True:

    user = input("\nYou: ").lower().strip()


    if user == "hi" or user == "hello" or user == "hey":
        print("Bot: Hello! How can I help you?")


    elif user == "good morning":
        print("Bot: Good morning! Have a great day!")


    elif user == "how are you":
        print("Bot: I am doing great! Thanks for asking.")


    elif user == "what is your name":
        print("Bot: I am CodeBot, your virtual assistant.")


    elif user == "what can you do":
        print("Bot: I can answer simple questions and chat with you.")


    elif "python" in user:
        print("Bot: Python is a beginner-friendly programming language used in AI, web development and automation.")


    elif "ai" in user:
        print("Bot: AI stands for Artificial Intelligence. It helps machines perform tasks that normally require human intelligence.")


    elif "who created you" in user:
        print("Bot: I was created as a Python internship project.")


    elif "how old are you" in user:
        print("Bot: I don't have an age. I am just a chatbot!")


    elif "how is the weather" in user:
        print("Bot: I cannot check live weather, but I hope it's pleasant!")


    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")


    elif user == "bye" or user == "exit":
        print("Bot: Goodbye! Have a nice day!")
        break


    else:
        print("Bot: Sorry, I don't understand that. Please ask something else.")
