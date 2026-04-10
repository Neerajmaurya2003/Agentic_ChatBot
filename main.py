from fastapi import FastAPI
from models import Message
from chat import generate_response


app=FastAPI()

# Temporary Storage Later Move into Mongodb
messages=[]

chat_messages=[]

@app.post("/chat")
def add_user_message(message:Message):
    messages.append(message)
    chat_messages.append({"role":message.source,"parts":[{"text":message.content}]})
    response=""
    for chunk in generate_response(chat_messages):
        if chunk.text:
            response +=chunk.text
    chat_messages.append({"role":"model","parts":[{"text":response}]})
    return{
        "response":response
    }
    


def main():
    print("Hello from python!")


if __name__ == "__main__":
    main()
