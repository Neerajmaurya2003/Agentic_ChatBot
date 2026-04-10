import os
from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime
from random import randint

load_dotenv()

MONGO_URI=os.getenv("MONGO_URI","")

assert MONGO_URI, ValueError

client=MongoClient(MONGO_URI)

db=client["chatdatabase"]
collection=db["chatcollection"]

# Dummy data
data={
    "chat_id":12,
    "title":"Agentic Ai",
    "content":[
        {
            "message_id":20,
            "source":"user",
            "content":"Define Agentic AI",
            "show":True,
            "timestamp":datetime.now()
        }
    ],
    "timestamp":datetime.now()
}


def create_new_chat(data:dict):
    id=randint(100000,999999)

    try:
        while collection.find({"chat_id":id}):
            id=randint(100000,999999)
        collection.insert_one({
            "chat_id":id,
            "title":"Xyz",
            "content":data[0]["content"],
            "timestamp":datetime.now()
            })
        return {
            "message":"New Chat Created Successfully"
        }
    except Exception as e:
        return{
            "message":"something Went Wrong",
            "error":e
        }
    


def retrieve_all_data():
    try:
        data= collection.find()
        return {
            "message":"Operation successfully Executed",
            "data":data
        }
    except Exception as e:
        return{
            "message":"Something Went Wrong",
            "error":e
        }



def add_chat(chat_id:int,new_data:dict):
    try:
        collection.update_one({"chat_id":chat_id},{"$push":{"content":new_data}})
        return {
            "status code":200,
            "message":"Chat successfully added"

        }
    except Exception as e:
        return {
            "message":"Something Went Wrong",
            "Error":e
        }

