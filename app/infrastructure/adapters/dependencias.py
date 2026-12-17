# DOMINIO
from app.domain.ports.user_port import UserPort


# CASOS DE USO
from app.application.users.GetUsers_use_case import GetUsersUseCase
from app.application.users.SaveUser_use_case import SaveUserUseCase

from app.infrastructure.adapters.output.connection import CreateConection
from app.infrastructure.adapters.output.user_repository import UserRepository
from app.infrastructure.adapters.output.product_repository import ProductRepository
from app.infrastructure.adapters.output.term_repository import TermRepository

from app.infrastructure.adapters.output.order_repository import OrderRepository

from app.infrastructure.adapters.output.shipment_repository import ShipmentRepository

from app.infrastructure.adapters.output.dispute_repository import DisputeRepository

from app.infrastructure.adapters.output.paypal_payment_gateway import PaypalPaymentGateway

from app.infrastructure.adapters.output.paypal_dispute_gateway import PaypalDisputeGateway

from app.infrastructure.adapters.output.conversation_repository import ConversationRepository

# Productos
from app.application.products.GetProducts_use_case import GetProductsUseCase
from app.application.products.SaveProduct_use_case import SaveProductUseCase

# Terms
from app.application.term.GetTerm_use_case import GetTermUseCase
from app.application.term.SaveTerm_use_case import SaveTermUseCase

# Order
from app.application.orders.SaveOrder_use_case import  SaveOrderUseCase
from app.application.orders.GetOrder_use_case import GetOrderUseCase
# Disputes
from app.application.disputes.SaveDispute_use_case import SaveDisputeUseCase
from app.application.disputes.GetDispute_use_case import GetDisputeUseCase

# Paypal
from app.application.Paypal.verify_order_use_case import PaypalVerifyOrderUseCase

from app.application.Paypal.paypal_dispute_use_case import PaypalDisputeUseCase

# Conversations 
from app.application.conversation.conversation_get_use_case import ConversationGetUseCase

from app.application.conversation.conversation_save_use_case import ConversationCreateUseCase

from fastapi import Request
# ADAPTADORES

# Terms
def adapter_get_terms(request:Request):
    connection_Status=request.app.state.connection
    terms_adapter=TermRepository(connection_Status)
    return GetTermUseCase(terms_adapter)

def adapter_save_terms(request:Request):
    connection_state=request.app.state.connection
    terms_adapter=TermRepository(connection_state)
    return SaveTermUseCase(terms_adapter)

# Usuarios

def adapter_get_user(request:Request):
    connection_status=request.app.state.connection
    user_adapter=UserRepository(connection_status)
    return GetUsersUseCase(user_port=user_adapter)

def adapter_save_user(request:Request):
    connection_status=request.app.state.connection
    user_adapter=UserRepository(connection_status)
    return SaveUserUseCase(user_port=user_adapter)

# Productos

def adapter_get_product(request:Request):
    connection_status=request.app.state.connection
    print(connection_status)
    product_adapter=ProductRepository(connection_status)
    return GetProductsUseCase(product_adapter)

def adapter_save_product(request:Request):
    connection_status=request.app.state.connection
    product_adapter=ProductRepository(connection_status)
    return SaveProductUseCase(product_adapter)

# Orders

def adapter_save_order(request:Request):
    connection_status=request.app.state.connection
    connection_client_paypal=request.app.state.paypal_client

    order_adapter=OrderRepository(connection_status)
    shipment_adapter=ShipmentRepository(connection_status)
    paypal_adapter=PaypalPaymentGateway(connection_client_paypal)
    return SaveOrderUseCase(order_adapter,shipment_adapter,paypal_adapter)

def adapter_get_order(request:Request):
    connection_status=request.app.state.connection
    order_adapter=OrderRepository(connection_status)
    return GetOrderUseCase(order_adapter) 
# Dispute 

def adapter_save_dispute(request:Request):
    connection_status=request.app.state.connection
    order_adapter=OrderRepository(connection_status)
    dispute_adapter=DisputeRepository(connection_status)
    return SaveDisputeUseCase(dispute_adapter,order_adapter)

def adapter_get_dispute(request:Request):
    connection_status=request.app.state.connection
    dispute_adapter=DisputeRepository(connection_status)
    return GetDisputeUseCase(dispute_adapter)
# PaypalPayments

def adapter_paypal_payment(request:Request):
    connection_status=request.app.state.connection
    connection_client=request.app.state.paypal_client
    paypal_adapter=PaypalPaymentGateway(connection_client)
    order_adapter=OrderRepository(connection_status)
    return PaypalVerifyOrderUseCase(paypal_adapter,order_adapter)

# PaypalDispute

def adapter_paypal_dispute(request:Request):
    #connection_status=request.app.state.connection
    connection_client=request.app.state.paypal_client
    paypal_dapter=PaypalDisputeGateway(connection_client)
    return PaypalDisputeUseCase(paypal_dapter)

# Conversations

def adapter_save_conversation(request:Request):
    connection_mongo=request.app.state.connection
    conversation_adapter=ConversationRepository(connection_mongo)
    return ConversationCreateUseCase(conversation_adapter)

def adapter_get_conversation(request:Request):
    connection_mongo=request.app.state.connection
    conversation_adapter=ConversationRepository(connection_mongo)
    return ConversationGetUseCase(conversation_adapter)
