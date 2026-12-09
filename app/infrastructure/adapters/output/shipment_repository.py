from app.domain.ports.shipment_port import ShipmentPort
from app.infrastructure.adapters.output.connection import CreateConection
import os
from pymongo.errors import ServerSelectionTimeoutError,PyMongoError,ConnectionFailure
from dotenv import load_dotenv
load_dotenv()
from bson import ObjectId
from datetime import datetime,timezone

class ShipmentRepository(ShipmentPort):

    def __init__(self,connection:CreateConection):
        self.collection_shipment=connection.get_collection(os.getenv("MONGO_TABLE_SHIPMENT"))

    async def get_by_order(self, order_id):
        try:
            
            result= await self.collection_shipment.find_one({"order_id":ObjectId(order_id)})

            if result is None:
                return None
            result["order_id"]=str(result["order_id"])
            return result
             
        except ServerSelectionTimeoutError as e:
            print(f"Error: No se pudo encontrar o conectar al servidor MongoDB: {e}")   
        except ConnectionFailure as e:
            print(f"Error de conexión con MongoDB: {e}")
        except PyMongoError as e:
            print(f"Error general de PyMongo: {e}") 
    
    
    async def save(self, shipment):
        try:            
            result=await self.collection_shipment.insert_one(shipment)
            return {
                "status":"success",
                "_id":str(result.inserted_id)
            }
        except ServerSelectionTimeoutError as e:
            print(f"Error: No se pudo encontrar o conectar al servidor MongoDB: {e}")   
        except ConnectionFailure as e:
            print(f"Error de conexión con MongoDB: {e}")
        except PyMongoError as e:
            print(f"Error general de PyMongo: {e}") 

    async def add_event(self, shipment_id, event):
        try:
            
            if not ObjectId.is_valid(shipment_id):
                raise ValueError("ID no valido")
            #event_dict=event.model_dump()
            result=await self.collection_shipment.update_one(
                {"_id":ObjectId(shipment_id)},
                {
                    "$push":{
                        "eventos":event
                    },
                    "$set":{
                        "estado":event["estado"],
                        "updated_at":datetime.now(timezone.utc)
                    }
                }
                )
            
            if result.matched_count == 0:
                return None
            
            return {
                "status":"success",
                "message":"Evento agregado correctamente"
            }
        
        except ServerSelectionTimeoutError as e:
            print(f"Error: No se pudo encontrar o conectar al servidor MongoDB: {e}")   
        except ConnectionFailure as e:
            print(f"Error de conexión con MongoDB: {e}")
        except PyMongoError as e:
            print(f"Error general de PyMongo: {e}") 
        