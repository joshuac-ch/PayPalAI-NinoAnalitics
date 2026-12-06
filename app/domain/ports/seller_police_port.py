from abc import abstractmethod,ABC
from app.domain.entities.SellerPolicy import SellerPolicy

# limiter del vendedor oferta maxima umbral de aprobacion
class SellerPolicePort(ABC):

    @abstractmethod
    async def get_by_seller(self,seller_id:str)->SellerPolicy | None:
        pass

    @abstractmethod
    async def save(self,policy:SellerPolicy) -> None:
        pass
    