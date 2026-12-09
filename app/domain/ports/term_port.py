from abc import abstractmethod,ABC
from app.domain.entities.Term import Term

class TermPort(ABC):

    @abstractmethod
    async def get(self,term_id)->Term | None:
        pass

    @abstractmethod 
    async def save(self,term:Term)->None:
        pass