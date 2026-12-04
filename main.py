from app.infrastructure.adapters.input.users_endpoints import router as router_users

from app.infrastructure.adapters.input.product_endpoints import router as router_products

from app.infrastructure.adapters.input.term_endpoints import router as router_terms

from app.infrastructure.adapters.input.order_endpoints import router as router_orders

from app.infrastructure.adapters.input.dispute_endpoints import router as router_dispute

from app.infrastructure.adapters.input.paypal_endpoint import router as router_paypal

from app.infrastructure.adapters.input.agent_endpoints import router as router_agent

from app.infrastructure.adapters.output.connection import CreateConection
from app.infrastructure.adapters.output.Paypal.paypal_client import PaypalClient

from fastapi import FastAPI,APIRouter,Request
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware


# Conexion Mongo
connection=CreateConection()

@asynccontextmanager
async def lifespan(app:FastAPI):
    await connection.connect()

    paypal_client=PaypalClient()

    app.state.connection= connection
    app.state.paypal_client=paypal_client

    yield

    await connection.close()
    await paypal_client.close()


app=FastAPI(lifespan=lifespan)
origins=["http://127.0.0.1:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

router=APIRouter()
router.include_router(router_users,prefix="/users",tags=["Users"])
router.include_router(router_products,prefix="/products",tags=["Products"])
router.include_router(router_terms,prefix="/terms",tags=["Terms"])
router.include_router(router_orders,prefix="/orders",tags=["Orders"])
router.include_router(router_dispute,prefix="/dispute",tags=["Dispute"])
router.include_router(router_paypal,prefix="/paypal",tags=["PaypalPayments"])
router.include_router(router_agent,prefix="/agent",tags=["Agents"])

app.include_router(router)



@app.get("/")
async def main():
    try:
        print("App corriendo")
        return "Corriendo app"
    except Exception as e:
        print("Ocurrio un error",e)    
