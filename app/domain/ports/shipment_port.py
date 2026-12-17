from abc import abstractmethod, ABC
from app.domain.entities.Shipment import Shipment
from app.domain.entities.TrackingEvent import TrakingEvent

# traking y eventos de entrega

class ShipmentPort(ABC):

    @abstractmethod
    async def get_by_order(self,order_id:str)-> Shipment | None:
        pass

    @abstractmethod
    async def save(self,shipment:Shipment)->None:
        pass

    @abstractmethod        
    async def add_event(self,shipment_id:str,event:TrakingEvent)-> None:
        pass
