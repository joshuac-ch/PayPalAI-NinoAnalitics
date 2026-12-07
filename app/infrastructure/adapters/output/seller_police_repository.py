from app.domain.ports.seller_police_port import SellerPolicePort
from app.infrastructure.adapters.output.connection import CreateConection
from dotenv import load_dotenv
import os
load_dotenv()
from bson import ObjectId
from pymongo.errors import PyMongoError, ConnectionFailure, ServerSelectionTimeoutError
class SellerPoliceRepository(SellerPolicePort):

    def __init__(self,connection:CreateConection):
        self.table_seller_police=connection.get_collection(os.getenv('MONGO_TABLE_SELLER_POLICE'))
        
    async def get_by_seller(self, seller_id):
        try:

            result_seller=await self.table_seller_police.find_one({"_id":ObjectId(seller_id)})
            
            if result_seller is None:
                return None
            result_seller["_id"]=str(result_seller["_id"])
            return result_seller
        
        except ConnectionFailure as e:
            print(f"Hubo un errro en fallo de conection {e}")
        except ServerSelectionTimeoutError as e:
            print(f"Problema de connection no sep uddo realizar una connection {e}")
        except PyMongoError as e:
            print(f"Error general de mongo {e}")  
           

    async def save(self, policy):
        try:
            dict_policy=policy.model_dump()
            await self.table_seller_police.insert_one(dict_policy)
            return {
                "status":"success"
            }                    
        except ConnectionFailure as e:
            print(f"Hubo un errro en fallo de conection {e}")
        except ServerSelectionTimeoutError as e:
            print(f"Problema de connection no sep uddo realizar una connection {e}")
        except PyMongoError as e:
            print(f"Errro general de mongo {e}")    
