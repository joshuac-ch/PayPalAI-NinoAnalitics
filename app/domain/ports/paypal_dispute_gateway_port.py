from abc import abstractmethod,ABC
from app.domain.entities.Dispute import Dispute
from app.domain.entities.Offer import Offer
from app.domain.entities.Evidence import Evidence

class PaypalDisputeGatewayPort(ABC):

    @abstractmethod
    async def get_dispute(self,paypal_dispute_id:str) -> Dispute:
        pass

    @abstractmethod    
    async def send_message(self,paypal_dispute_id: str,message:str) -> None:
        pass

    @abstractmethod
    async def make_offer(self,paypal_dispute_id: str,offer: Offer,note:str) -> None:
        pass

    @abstractmethod
    async def provide_evidence(self, paypal_dispute_id: str, evidences:list[Evidence]):
        pass

    @abstractmethod
    async def accept_claim(self,paypal_dispute_id: str, note:str) -> None:
        pass 

    @abstractmethod
    async def escalate(self,paypal_dispute_id: str, note:str) -> None: 
        pass    