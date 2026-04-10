from pydantic import BaseModel
from typing import Optional
from datetime import datetime



class Message(BaseModel):
    message_id:Optional[int]=None
    source:str
    content:str
    show:Optional[bool]=None
    timestanp:Optional[datetime]=None



class DatabaseEntity(BaseModel):
    chat_id:int
    title:str
    content:list[Message]
    timestamp:Optional[datetime]=None


