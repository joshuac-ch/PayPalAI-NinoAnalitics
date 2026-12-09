from abc import abstractmethod,ABC
from app.domain.entities.Product import Producto
class ProductPort(ABC):

    @abstractmethod
    async def get(self,product_id:str)->Producto| None:
        pass

    @abstractmethod
    async def save(self,product:Producto)->None:
        pass

    @abstractmethod
    async def list_product(self)->list[Producto]:
        pass