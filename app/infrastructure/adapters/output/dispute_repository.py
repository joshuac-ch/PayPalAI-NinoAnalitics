from app.domain.ports.dispute_port import DisputePort
from app.infrastructure.adapters.output.connection import CreateConection

from pymongo.errors import PyMongoError,ConnectionFailure,ServerSelectionTimeoutError
from dotenv import load_dotenv
import os
from datetime import datetime,timezone
from bson import ObjectId
from dataclasses import asdict
load_dotenv()

class DisputeRepository(DisputePort):

    def __init__(self,connection:CreateConection):
        self.collection_dispute=connection.get_collection(
            os.getenv('MONGO_TABLE_DISPUTE'))

    async def get(self, dispute_id):
        try:

            result=await self.collection_dispute.find_one({"_id":ObjectId(dispute_id
            )})
            
            if result is None:
                return None
            result["_id"]=str(result["_id"])
            return result

        except ConnectionFailure as e:
            return f"Errro de conection fallida {e}"    
        except ServerSelectionTimeoutError as e:
            return f"Error en el tiempo de connexion {e}"    
        except PyMongoError as e:
            return f"Error general de pymongo {e}"              

    async def get_by_paypal_id(self, paypal_id):
        return await super().get_by_paypal_id(paypal_id)

    async def save(self, dispute):
        try:
            dispute_dict=dispute.model_dump()
            
            create_dispute=await self.collection_dispute.insert_one(dispute_dict)

            return {
                "status":"success"
            }
        except ConnectionFailure as e:
            return f"Errro de conection fallida {e}"    
        except ServerSelectionTimeoutError as e:
            return f"Error en el tiempo de connexion {e}"    
        except PyMongoError as e:
            return f"Error general de pymongo {e}"    
            
    # Implementacion de estas 2 
    async def add_evidence(self, dispute_id, evidence):
        try:
            find_dispute=await self.collection_dispute.update_one(
                {"_id":ObjectId(dispute_id)},
                {
                "$push":{
                    "evidences":evidence.model_dump()
                },
                "$set":{
                    "updated_at":datetime.now(timezone.utc)
                }
            })
            if find_dispute.matched_count==0:
                return None
                       
            
            return {
                "status":"success"
            }
        except ConnectionFailure as e:
            return f"Errro de conection fallida {e}"    
        except ServerSelectionTimeoutError as e:
            return f"Error en el tiempo de connexion {e}"    
        except PyMongoError as e:
            return f"Error general de pymongo {e}"  

    async def add_offer(self, dispute_id, offer):
        try:
            find_disput=await self.collection_dispute.update_one(
                {"_id":ObjectId(dispute_id)},
                {
                    "$push":{"offers":offer.model_dump()},
                    "$set":{"updated_at":datetime.now(timezone.utc)}
                 }
            )

            if find_disput.matched_count==0:
                return None

            return {
                "status":"success"
            }
        except ConnectionFailure as e:
            return f"Errro de conection fallida {e}"    
        except ServerSelectionTimeoutError as e:
            return f"Error en el tiempo de connexion {e}"    
        except PyMongoError as e:
            return f"Error general de pymongo {e}"  
     
    async def list_open(self, seller_id = None):
        return await super().list_open(seller_id)

    async def list_seller(self, seller_id):
        try:
            cursor=self.collection_dispute.find({"seller_id":seller_id})
            disputes=await cursor.to_list(length=None)
            for dispute in disputes:
                dispute["_id"]=str(dispute["_id"])
            return disputes
            
        except ConnectionFailure as e:
            return f"Errro de conection fallida {e}"    
        except ServerSelectionTimeoutError as e:
            return f"Error en el tiempo de connexion {e}"    
        except PyMongoError as e:
            return f"Error general de pymongo {e}" 
        