from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Request body structure
class Message(BaseModel):
    text: str

# Simple chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi there! 👋"
    elif "how are you" in user_input:
        return "I'm just code, but I'm doing great! 😄"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day 👋"
    else:
        return "I don't understand, try something else."

# POST API (important)
@app.post("/chat")
def chat(message: Message):
    reply = chatbot_response(message.text)
    return {"reply": reply}