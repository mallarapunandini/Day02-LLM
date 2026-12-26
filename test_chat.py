
from studybuddy.chat import chat

history = []

print("===== STUDYBUDDY CHAT =====")
print("Type 'exit' to stop.")

while True:

    user_text = input("\nYou: ")

    if user_text.lower() == "exit":
        break

    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply)

    print("\nMessages in memory:", len(history))
