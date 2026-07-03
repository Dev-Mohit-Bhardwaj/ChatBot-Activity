import os
from google import genai

# The client automatically picks up your GEMINI_API_KEY environment variable
client = genai.Client()

# We use gemini-3.5-flash as it is fast and efficient
chat = client.chats.create(model="gemini-3.5-flash")

print("🤖 Chatbot initialized! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        break
        
    response = chat.send_message(user_input)
    print(f"\nGemini: {response.text}\n")