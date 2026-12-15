from pymongo import AsyncMongoClient
from dotenv import load_dotenv
import os
load_dotenv()

class CreateConection():
    _insinstance=None

    def __new__(cls):
        if cls._insinstance is None:
            cls._insinstance = super().__new__(cls)
            cls._insinstance.client = None
            cls._insinstance.db = None
        return cls._insinstance

    async def connect(self):
        if self.client is None:
            self.client = AsyncMongoClient(
                os.getenv("MONGO_URL")
            )

            self.db = self.client[os.getenv("MONGO_DB")]

            await self.client.admin.command("ping")

            print("Conexión asíncrona con MongoDB exitosa")

    def get_collection(self, collection_name: str):
        if self.db is None:
            raise RuntimeError("MongoDB todavía no está conectado")

        return self.db[collection_name]

    async def close(self):
        if self.client is not None:
            await self.client.close()
            self.client = None
            self.db = None
   

 