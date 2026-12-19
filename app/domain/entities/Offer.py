from dataclasses import dataclass
from datetime import datetime
from enum import Enum

@dataclass
class Offer:
    
    monto           : float
    tipo            : str
    currency        : str
    propuesta_por   : str
    razon           : str
    estado          : str
    created_at      : datetime
    updated_at      : datetime
