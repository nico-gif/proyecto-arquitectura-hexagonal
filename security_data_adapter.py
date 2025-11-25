from .repository_interface import SecurityDataRepository
import hashlib
from typing import Final, Optional, Dict

def _generate_static_hash(data: str) -> str:
    """Genera el hash SHA-256 para una cadena de datos dada."""
    return hashlib.sha256(data.encode('utf-8')).hexdigest()

COMPROMISED_HASHES: Final[Dict[str, Dict[str, str]]] = {
    _generate_static_hash("test@comprometido.cl"): {
        "severity": "5 (CRÍTICO)", "source": "Foro CTI [Stealer Log]", "date": "2025-11-18"
    },
    _generate_static_hash("12345678k"): {
        "severity": "5 (CRÍTICO)", "source": "Fuga Local [Servidor Legado]", "date": "2023-05-20"
    }
}

class InMemorySecurityAdapter(SecurityDataRepository):
    
    def get_data_by_hash(self, hash_value: str) -> Optional[Dict[str, str]]:
        """Busca en el diccionario simulado."""
        return COMPROMISED_HASHES.get(hash_value)