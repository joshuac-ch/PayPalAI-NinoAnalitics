from abc import ABC,abstractmethod
from app.domain.entities.AuditEvent import AuditEvent

class AuditLogPort(ABC):

    @abstractmethod
    async def record(self,event:AuditEvent)->None:
        pass

    @abstractmethod
    async def list_by_dispute(self,dispute_id:str)->list[AuditEvent]:
        pass

    @abstractmethod
    async def list_by_order(self,order_id:str)->list[AuditEvent]:
        pass
    