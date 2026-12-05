from app.domain.ports.paypal_payment_gateway_port import PaypalPaymentGatewayPort
from app.infrastructure.adapters.output.Paypal.paypal_client import PaypalClient
from app.domain.value_objects.payment_confirmation import PaymentConfirmation

from datetime import datetime
from decimal import Decimal
import httpx

class PaypalPaymentGateway(PaypalPaymentGatewayPort):

    def __init__(self,paypal_client:PaypalClient):
        self.paypal_client=paypal_client

    async def create_order(self, order,reference_id):
        order_dict=order.model_dump()
        print("ORDER RECIBIDA",order_dict)
        data=await self.paypal_client.request(
            "POST",
            "/v2/checkout/orders",
            json={
                "intent":"CAPTURE",
                "purchase_units":[
                    {
                        "reference_id":reference_id,
                        "amount":{
                            "currency_code":order_dict["currency"],
                            "value":f"{order_dict['monto']:.2f}"
                        }
                    }
                ],
                "payment_source":{
                    "paypal":{
                        "experience_context":{
                            "return_url":"http://localhost:5173/payment/success",
                            "cancel_url": "http://localhost:5173/payment/cancel",
                            "user_action": "PAY_NOW"
                        }
                    }
                }
            }
        )
        approval_url=next(
            (
                link["href"]
                for link in data.get("links",[])
                if link["rel"] == "payer-action"
            ),
            None
        )
        print("PAYPAL CREATE ORDER:", data)

        if not approval_url:
            raise ValueError("Paypal no devolvio el enlace de aprobacion")
        return {
            "id": data["id"],
            "status":data["status"],
            "approve_url":approval_url 
        }
    
    async def capture(self, paypal_order_id):
        data = await self.paypal_client.request(
            "POST",
            f"/v2/checkout/orders/{paypal_order_id}/capture"
        )
        print("PAYPAL CAPTURE",data)
        purchase_units= data.get("purchase_units",[])
        if not purchase_units:
            raise ValueError("Paypal no devolvio purchase_units")
        
        captures= purchase_units[0].get('payments',{}).get("captures",[])

        if not captures:
            raise ValueError("Paypal no devolvio ninguna captura")

        capture=captures[0]
        amount_data=capture["amount"]
        return PaymentConfirmation(
            capture_id=capture["id"],
            status=capture["status"],
            amount=Decimal(amount_data["value"]),
            currency=amount_data["currency_code"],
            created_at=datetime.fromisoformat(
                capture["create_time"].replace("Z","+00:00")
            ) if capture.get("create_time") else None
        )
    

    

    async def get_capture(self, capture_id)->PaymentConfirmation|None:
        try:
            data= await self.paypal_client.request(
                "GET",
                f"/v2/payments/captures/{capture_id}"
            )
            print("PAYPAL DATA",data)
            amount_data= data["amount"]
            created_at=None
            if data.get("create_time"):
                created_at=datetime.fromisoformat(
                    data["create_time"].replace("Z","+00:00")
                )
            print("PAYPAL DATA",data)    
            return PaymentConfirmation(
                capture_id=data["id"],
                status=data["status"],
                amount=Decimal(amount_data["value"]),
                currency=amount_data["currency_code"],
                created_at=created_at
            )

        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise   