from fastapi import APIRouter,Depends
from app.infrastructure.adapters.dependencias import adapter_save_order,adapter_get_order
from app.infrastructure.adapters.input.schemas.Order import OrderScheme
router=APIRouter()

@router.post("/create-order/")
async def create_order(order:OrderScheme,
                       adapter_save_order=Depends(adapter_save_order)):
    try:
        return await adapter_save_order.execute(order)
    except Exception as e:
        return f"Ocurrio un error en  createOrder {e}"    

@router.post("/capture-order")
async def capture_order(paypal_order_id:str,adapter_save_order=Depends(adapter_save_order)):
    try:
        return await adapter_save_order.capture_order_payment(paypal_order_id)
    except Exception as e:
        return f"Error en capture order {e}"  

@router.get("/get/")
async def get_orders(order_id,adapter_get_order=Depends(adapter_get_order)):
    try:
        return await adapter_get_order.get_order(order_id)
    except Exception as e:
        return f"Error en getOrders {e}"


@router.get("/g/paypal")
async def get_order_by_paypal(paypal_id,adapter_get_order=Depends(adapter_get_order)):
    try:
        return await adapter_get_order.get_order_by_paypal_id(paypal_id)  
    except Exception as e:
        return  f"Error en getOrderbyPaypal {e}"  
