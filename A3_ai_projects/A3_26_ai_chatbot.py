r"""Python Zero-to-Practice | A3 AI projects | Lesson 26: 26. AI Chatbot

Build a conversational chatbot with an LLM API. The conversation history is
sent each time so the bot remembers earlier messages.

Run:  python A3_26_ai_chatbot.py

Expected output:
    Example session:
    You: What is a list?
    Bot: A list is an ordered, changeable collection of items written in square brackets.
"""

# pip install openai
# Requires: an API key in the OPENAI_API_KEY environment variable
# The library for talking to OpenAI models
from openai import OpenAI

MODEL = "gpt-4o-mini"                 # use any chat model available to your account
client = OpenAI()                     # reads OPENAI_API_KEY automatically

# The system message tells the bot how to behave
history = [{"role": "system", "content": "You are a friendly Python tutor. Keep answers short."}]
print("Type 'quit' to stop.")

# Chat until the user types quit
while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"quit", "exit"}:
        break
    # Add your message to the conversation
    history.append({"role": "user", "content": user_text})
    # Send the whole conversation so the bot has context
    response = client.chat.completions.create(model=MODEL, messages=history)
    # Pull the reply text out of the response
    answer = response.choices[0].message.content
    history.append({"role": "assistant", "content": answer})    # remember the reply
    print("Bot:", answer)
