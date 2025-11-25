from flask import request, jsonify
from ..domain.service import CTIExposureService
from ..domain.entities import CTIResult, InputDataError
import logging

logger = logging.getLogger(__name__)

class APIResponse:
    """Clase estática para estandarizar las respuestas JSON."""
    @staticmethod
    def success(data: dict, status_code: int = 200):
        response_data = {"status": "success", "data": data}
        return jsonify(response_data), status_code

    @staticmethod
    def error(message: str, status_code: int = 400):
        return jsonify({"status": "error", "message": message}), status_code

class APIController:
    """Controlador para endpoints JSON (Adaptador Primario)."""
    def __init__(self, service: CTIExposureService):
        self.service = service

    def check_exposure(self):
        try:
            data = request.json.get('data') 
            
            if not data:
                return APIResponse.error("Campo 'data' requerido en el cuerpo JSON.", 400)
            
            input_data = data.strip()
            
            result: CTIResult = self.service.check_exposure_and_classify(input_data)
            
            # Convierte la entidad inmutable a dict
            return APIResponse.success(result.to_dict(), 200)
        
        except InputDataError as e:
            # Errores de negocio (e.g., dato mal formado)
            return APIResponse.error(str(e), 400)
            
        except AttributeError:
            return APIResponse.error("Cuerpo de la solicitud no es JSON válido.", 400)
            
        except Exception as e:
            # Errores de servidor (Registra el error)
            logger.error(f"Error crítico en APIController: {e}", exc_info=True)
            return APIResponse.error("Error interno del servidor.", 500)