from app.domain.ports.order_port import OrderPort

class GetOrderUseCase:

    def __init__(self,order_port:OrderPort):
        self.order_port=order_port

     
    async def get_order(self,order_id):
        try:
            return await self.order_port.get(order_id) 
        except Exception as e:
            return f"GetOrder error {e}"

    async def get_order_by_paypal_id(self,paypal_id):
        try:
            return await self.order_port.get_by_paypal_id(paypal_id)
        except Exception as e:
            return f" get_order_by_paypap_id error {e}"        