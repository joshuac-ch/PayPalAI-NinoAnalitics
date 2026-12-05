from dataclasses import dataclass
from datetime import datetime
from pydantic import BaseModel

@dataclass
class MessageScheme(BaseModel):

    author      : str
    content     : str 
    fecha       : datetime
    created_at  : datetime 

@dataclass
class ConversationScheme:   
    messages    : list[MessageScheme]
    dispute_id  : str
    created_at  : datetime