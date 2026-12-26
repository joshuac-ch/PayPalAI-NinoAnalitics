from app.domain.ports.dispute_port import DisputePort


class GetDisputeUseCase:

    def __init__(self,dispute_port:DisputePort):
        self.dispute_port=dispute_port


    async def list_seller_history(self,seller_id):
        try:
            return await self.dispute_port.list_seller(seller_id)
        except Exception as e:
            return f"Error en list_seller_history {e}"    