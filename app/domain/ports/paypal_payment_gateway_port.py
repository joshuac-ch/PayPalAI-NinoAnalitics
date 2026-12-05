from abc import abstractmethod, ABC
from dataclasses import dataclass
from app.domain.entities.Order import Order
from app.domain.value_objects.payment_confirmation import PaymentConfirmation
@dataclass
class PaypalOrderRef:
    id: str
    status: str
    approve_url: str | None = None

# crear y capturar ordenes de pago del sandbox de paypal | leer transacciones
class PaypalPaymentGatewayPort(ABC):

    @abstractmethod
    async def create_order(self,order:Order,reference_id: str) -> PaypalOrderRef:
        pass

    @abstractmethod
    async def capture(self,paypal_order_id:str) -> PaypalOrderRef:
        pass

    

    @abstractmethod
    async def get_capture(self, capture_id: str) ->  PaymentConfirmation | None:
        pass
    

