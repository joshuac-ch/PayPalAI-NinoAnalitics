from app.domain.ports.order_port import OrderPort
from pymongo.errors import ConnectionFailure,ServerSelectionTimeoutError,PyMongoError
from app.infrastructure.adapters.output.connection import CreateConection
from dotenv import load_dotenv
import os
load_dotenv()
from bson import ObjectId
from datetime import datetime,timezone 

class OrderRepository(OrderPort):

    def __init__(self,connection:CreateConection):
        self.collection_order=connection.get_collection(os.getenv("MONGO_TABLE_ORDER"))

    async def get(self, order_id):
        try:
            cursor=self.collection_order.find({"_id":ObjectId(order_id)})
            result=await cursor.to_list()
            for res in result:
                res["_id"]=str(res["_id"])
            
            return result
        
        except ConnectionFailure as e:
            print(f"Ocurrio un error en la connexion {e}")    
        except ServerSelectionTimeoutError as e:
            print(f"Ocurrio un error en el timpo de conexion {e}")
        except PyMongoError as e:
            print(f"Ocurrio un erro general mongo {e}")  

    async def get_by_paypal_id(self, paypal_id):
        try:
            return "nada implementado"
        except ConnectionFailure as e:
            print(f"Ocurrio un error en la connexion {e}")    
        except ServerSelectionTimeoutError as e:
            print(f"Ocurrio un error en el timpo de conexion {e}")
        except PyMongoError as e:
            print(f"Ocurrio un erro general mongo {e}")   
            
    async def get_paypal_order_id(self, paypal_order_id):
            try:
                find_order_paypal=await self.collection_order.find_one({"paypal_order_id":paypal_order_id})
                if find_order_paypal is None:
                    return None
                return find_order_paypal
            except Exception as e:
                return f"Error get_paypal_order_id {e}"
            
    async def save(self, order):
        try:
            print("Order antes",order)
            order_dict=order.model_dump()
            print("Order desupes",order_dict)

            result=await self.collection_order.insert_one(order_dict)
            return {        
                "_id":str(result.inserted_id),        
                "status":"success"
            }
        
        except ConnectionFailure as e:
            print(f"Ocurrio un error en la connexion {e}")    
        except ServerSelectionTimeoutError as e:
            print(f"Ocurrio un error en el timpo de conexion {e}")
        except PyMongoError as e:
            print(f"Ocurrio un erro general mongo {e}")    

    async def list_by_seller(self, seller_id):
        try:
            return ""
        except ConnectionFailure as e:
            print(f"Ocurrio un error en la connexion {e}")    
        except ServerSelectionTimeoutError as e:
            print(f"Ocurrio un error en el timpo de conexion {e}")
        except PyMongoError as e:
            print(f"Ocurrio un erro general mongo {e}") 

    async def update_paypal_order(self, order_id, paypal_order_id):
        try:
                
            if not ObjectId.is_valid(order_id):
                raise ValueError("ID no valido")
            #event_dict=event.model_dump()
            result=await self.collection_order.update_one(
                {"_id":ObjectId(order_id)},
                {
                    "$set":{
                        "paypal_order_id":paypal_order_id,
                        "payment_status": "PENDING",
                        "updated_at": datetime.now(timezone.utc)
                    }
                }
                )
            
            if result.matched_count == 0:
                return None
            
            return {
                "status":"success",
                "message":"Orden actualizada correctamente"
            }
        
        except ServerSelectionTimeoutError as e:
            print(f"Error: No se pudo encontrar o conectar al servidor MongoDB: {e}")   
        except ConnectionFailure as e:
            print(f"Error de conexión con MongoDB: {e}")
        except PyMongoError as e:
            print(f"Error general de PyMongo: {e}") 