from abc import ABC, abstractmethod
from typing import Optional, Dict

class SecurityDataRepository(ABC):
    """
    [PUERTO SECUNDARIO] Define el contrato para el acceso a datos CTI.
    """
    @abstractmethod
    def get_data_by_hash(self, hash_value: str) -> Optional[Dict[str, str]]:
        """Busca y retorna los detalles de la exposición por el valor hash."""
        raise NotImplementedError