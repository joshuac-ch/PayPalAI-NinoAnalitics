from fastapi import APIRouter,Depends
from app.infrastructure.adapters.dependencias import adapter_save_conversation,adapter_get_conversation
from app.infrastructure.adapters.input.schemas.Conversation import ConversationScheme,MessageScheme

router=APIRouter()

@router.get("/g/conversation/{dispute_id}/")
async def get_conversation(dispute_id,
                           adapter_get_conversation=Depends(adapter_get_conversation)):
    try:
        return await adapter_get_conversation.get_conversation(dispute_id)
    except Exception as e:
        return f"Error en getConversation {e}"    

@router.post("/c/conversation/")
async def create_conversation(conversation:ConversationScheme,adapter_save_conversation=Depends(adapter_save_conversation)):
    try:
        return await adapter_save_conversation.create_conversation(conversation)
    except Exception as e:
        return f"Error en create_conversation {e}"

@router.post("/s/message/conversation")
async def send_message(conversation_id,message:MessageScheme,adapter_save_conversation=Depends(adapter_save_conversation)):
    try:
        return await adapter_save_conversation.send_message_conversation(conversation_id,message)
    except Exception as e:
        return f"Error en send_message {e}"  


       


@router.get("/search")
async def search_agent():
    try:
       return ""
    except Exception as e:
        return "Ocurrio un errro en search_Agent {e}"    