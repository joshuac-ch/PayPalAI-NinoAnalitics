
from app.infrastructure.adapters.output.connection import CreateConection
from app.domain.ports.conversation_port import ConversationPort
from pymongo.errors import ConnectionFailure,ServerSelectionTimeoutError,PyMongoError
from bson import ObjectId
from dotenv import load_dotenv
from datetime import datetime, timezone
from dataclasses import asdict
import os
load_dotenv()

class ConversationRepository(ConversationPort):

    def __init__(self,connection:CreateConection):
        self.collection_conversation=connection.get_collection(os.getenv("MONGO_COLLECTION_CONVERSATION"))

    async def create(self, conversation):
        try:
            conversation=await self.collection_conversation.insert_one(
                asdict(conversation)
            )
            return {
                "_id":str(conversation.inserted_id),
                "status":"success",
                "message":"Se creo la conversation"
            }
        except ServerSelectionTimeoutError as e:
            return f"Error en tiempo de conection {e}"
        except ConnectionFailure as e:
            return f"Fallo la conexion {e}"
        except PyMongoError as e:
            return f"Mongo Errors {e}"     

    async def add_message(self, conversation_id, message):
            try:
                find_conversation=await self.collection_conversation.update_one(
                    {"_id":ObjectId(conversation_id)},
                    {
                        "$push":{
                            "messages":asdict(message)
                        },
                        "$set":{"updated_at":datetime.now(timezone.utc)}
                    }
                )
                if find_conversation.matched_count==0:
                    return None
                return {
                    "status":"success",
                    "message":"Se agrego el mensaje a la conversation"
                }
            except ServerSelectionTimeoutError as e:
                return f"Error en tiempo de conection {e}"
            except ConnectionFailure as e:
                return f"Fallo la conexion {e}"
            except PyMongoError as e:
                return f"Mongo Errors {e}"
            
    async def get_by_dispute(self, dispute_id):
            try:
                result=await self.collection_conversation.find_one({"dispute_id":dispute_id})
                if result is None:
                    return None
                result["_id"]=str(result["_id"])
                return result
            except ServerSelectionTimeoutError as e:
                return f"Error en tiempo de conection {e}"
            except ConnectionFailure as e:
                return f"Fallo la conexion {e}"
            except PyMongoError as e:
                return f"Mongo Errors {e}"

      
   
        