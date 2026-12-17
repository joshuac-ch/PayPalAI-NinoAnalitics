from abc import ABC,abstractmethod
from app.domain.entities.User import User

class UserPort(ABC):

    @abstractmethod
    async def get(self,user_id:str)->User | None:
        pass

    @abstractmethod
    async def save(self,user:User)->None:
        pass
