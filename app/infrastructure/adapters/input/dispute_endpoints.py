from fastapi import APIRouter,Depends
from app.infrastructure.adapters.dependencias import adapter_save_dispute,adapter_get_dispute
from app.infrastructure.adapters.input.schemas.Dispute import DisputeScheme
from app.infrastructure.adapters.input.schemas.Evidence import EvidenceScheme
from app.infrastructure.adapters.input.schemas.Offer import OfferScheme
router=APIRouter()

@router.post("/open-dispute/")
async def openDispute(dispute:DisputeScheme,
                      adapter_save_dispute=Depends(adapter_save_dispute)):
    try:
        return await adapter_save_dispute.execute(dispute)        
    except Exception as e:
        return f"Ocurrio un error {e}" 

@router.post("/a/evidence/")
async def add_evidence(dispute_id,evidence:EvidenceScheme,adapter_save_dispute=Depends(adapter_save_dispute)):
    try:
        return await adapter_save_dispute.add_evidence_dispute(dispute_id,evidence)
    except Exception as e:
        return f"Error en add_evidence {e}"  


@router.post("/a/offer/")
async def add_offer(dispute_id,offer:OfferScheme,adapter_save_dispute=Depends(adapter_save_dispute)):
    try:
        return await adapter_save_dispute.add_offer_dispute(dispute_id,offer)
    except Exception as e:
        return f"Error en add_offer {e}"           

@router.get("/history-seller/")
async def history_seller(seller_id,adapter_get_dispute=Depends(adapter_get_dispute)):
    try:
       return await adapter_get_dispute.list_seller_history(seller_id) 
    except Exception as e:
        return f"Error en history seller {e}"