from dataclasses import dataclass
from typing import Final, ClassVar, Dict, Any

# ==========================================================================
# EXCEPCIONES DEL DOMINIO
# ==========================================================================

class DomainError(Exception):
    """Clase base para todas las excepciones específicas del dominio (negocio)."""
    pass

class InputDataError(DomainError):
    """
    Excepción específica para errores de validación de entrada en la capa de Dominio.
    """
    def __init__(self, message: str = "Entrada de datos inválida.", details: str | None = None):
        super().__init__(message)
        self.message = message
        self.details = details
    
    def __str__(self) -> str:
        """Formatea el error para una presentación legible."""
        base_str = self.message
        if self.details:
            # Opción para mostrar detalles solo en logs o de forma más limpia en el front-end
            return f"{base_str}" 
        return base_str

# ==========================================================================
# ENTIDADES DEL DOMINIO
# ==========================================================================

@dataclass(slots=True, frozen=True)
class CTIResult:
    """
    Entidad inmutable que representa el resultado de una consulta CTI.
    """
    # Atributos obligatorios
    match: Final[bool]
    hash_input: Final[str]
    recommendation: Final[str]

    # Atributos opcionales (Detalles de la exposición)
    severity: str | None = None
    source: str | None = None
    date: str | None = None
    
    SERVICE_NAME: ClassVar[str] = "RutCheck Pro CTI"

    def to_dict(self) -> Dict[str, Any]:
        """Convierte la entidad a un diccionario, excluyendo los valores None."""
        return {
            k: v for k, v in self.__dict__.items() if v is not None and not k.startswith("SERVICE_NAME")
        }