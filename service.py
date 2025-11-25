import hashlib
import re
from typing import Final, Dict, Any, Optional

from .entities import CTIResult, InputDataError
from ..infrastructure.repository_interface import SecurityDataRepository 

# CONSTANTES DE DOMINIO
MIN_INPUT_LENGTH: Final[int] = 5
RECOMMENDATION_MATCH: Final[str] = "ACCIÓN INMEDIATA: Forzar cambio de contraseña y aplicar MFA."
RECOMMENDATION_NO_MATCH: Final[str] = "No se detectaron coincidencias conocidas. Mantenga la Ciberhigiene."
RUT_REGEX: Final[str] = r'^\d{1,3}(\.\d{3})*[\-]?[\dk]$'

class CTIExposureService:
    def __init__(self, data_repo: SecurityDataRepository):
        self.data_repo: Final[SecurityDataRepository] = data_repo
        
    def _normalize_input(self, data: str) -> str:
        normalized_data = data.lower().strip()
        if re.search(RUT_REGEX, normalized_data):
            normalized_data = re.sub(r'[.\-]', '', normalized_data)
        return normalized_data

    def _generate_sha256_hash(self, data: str) -> str:
        normalized_data = self._normalize_input(data)
        return hashlib.sha256(normalized_data.encode('utf-8')).hexdigest()

    def check_exposure_and_classify(self, input_data: str) -> CTIResult:
        
        if not input_data or len(input_data.strip()) < MIN_INPUT_LENGTH:
            raise InputDataError(f"Entrada inválida o demasiado corta (mínimo {MIN_INPUT_LENGTH} caracteres).")
        
        input_hash: str = self._generate_sha256_hash(input_data)
        
        # 🟢 Llama al repositorio vía interfaz
        match_data: Optional[Dict[str, str]] = self.data_repo.get_data_by_hash(input_hash)
        
        if match_data:
            return CTIResult(
                match=True,
                hash_input=input_hash,
                severity=match_data.get("severity"), 
                source=match_data.get("source"),
                date=match_data.get("date"),
                recommendation=RECOMMENDATION_MATCH
            )
        else:
            return CTIResult(
                match=False,
                hash_input=input_hash,
                recommendation=RECOMMENDATION_NO_MATCH
            )