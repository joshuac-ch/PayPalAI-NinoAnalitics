from app.domain.ports.paypal_dispute_gateway_port import PaypalDisputeGatewayPort
from app.infrastructure.adapters.output.Paypal.paypal_client import PaypalClient
class PaypalDisputeGateway(PaypalDisputeGatewayPort):

    def __init__(self,paypal_client:PaypalClient):
        self.paypal_client=paypal_client

    async def get_dispute(self, paypal_dispute_id):
        data = await self.paypal_client.request(
            "GET",
            f"/v1/customer/disputes/{paypal_dispute_id}"
        )
        return data

    async def send_message(self, paypal_dispute_id, message):
        data = await self.paypal_client.request(
            "POST",
            f"/v1/customer/disputes/{paypal_dispute_id}/send-message",
            json={
                "message":message
            }
        )
        return data

    async def make_offer(self, paypal_dispute_id, offer, note):
        data = await self.paypal_client.request(
            "POST",
            f"/v1/customer/disputes/{paypal_dispute_id}/make-offer",
            json={
                "note":note,
                "offer_type":offer.tipo,
                "offer_amount":{
                    "currency_code":offer.currency,
                    "value":str(offer.amount)
                }
            }
        )
        return data

    async def provide_evidence(self, paypal_dispute_id, evidences):
        data =  await self.paypal_client.request(
            "POST",
            f"/v1/customer/disputes/{paypal_dispute_id}/provide-evidence",
            json={
                "evidences":evidences
            }
        )
        return data

    # Opcional
    async def accept_claim(self, paypal_dispute_id, note):
        data = await self.paypal_client.request(
            "POST",
            f"/v1/customer/disputes/{paypal_dispute_id}/accept-claim"
        )

    # Opcional
    async def escalate(self, paypal_dispute_id, note):
        data = await self.paypal_client.request(
            "POST",
            f"/v1/customer/disputes/{paypal_dispute_id}/escalate"
        )
    