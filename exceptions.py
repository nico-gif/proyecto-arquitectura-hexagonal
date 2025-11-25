# Asumimos que DomainError está definido en el mismo archivo (entities.py) 
# o ha sido importado.

class DomainError(Exception):
    """Clase base para todas las excepciones específicas del dominio (negocio)."""
    pass

class InputDataError(DomainError):
    """
    Excepción específica lanzada cuando la entrada de datos (email/RUT)
    no pasa las reglas de validación del servicio de dominio.
    """
    def __init__(self, message: str = "Entrada de datos inválida.", details: str | None = None):
        """
        Inicializa la excepción con un mensaje y detalles opcionales.
        
        Args:
            message: Mensaje principal del error (ej. "Entrada demasiado corta").
            details: Detalles adicionales sobre la falla de validación.
        """
        super().__init__(message)
        self.details = details
        # Almacenamos el mensaje principal en el atributo estándar 'message' 
        self.message = message 
    
    def __str__(self) -> str:
        """
        Define cómo se representa la excepción como cadena.
        Útil para mostrar el error al usuario final.
        """
        base_str = f"{self.message}"
        if self.details:
            return f"{base_str} (Detalle: {self.details})"
        return base_str