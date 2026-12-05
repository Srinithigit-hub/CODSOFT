# Rule-Based Chatbot
# Author: Srinithi S P

print("--- Srinithi's Assistant Bot ---")
print("Ask me about: hello, college, skills, hobby, goal (type 'exit' to quit)")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you 😊")
    elif "college" in user:
        print("Bot: I study B.Tech IT at V.S.B. College of Engineering.")
    elif "skill" in user:
        print("Bot: I know HTML, CSS, JavaScript and Python.")
    elif "hobby" in user or "game" in user:
        print("Bot: I love playing football! It teaches me teamwork.")
    elif "goal" in user:
        print("Bot: My goal is to become a successful Front-End Developer.")
    elif user == "exit":
        print("Bot: Thank you for chatting. Goodbye! 👋")
        break
    else:
        print("Bot: Sorry, I didn't understand. Try: college, skills, hobby or goal.")