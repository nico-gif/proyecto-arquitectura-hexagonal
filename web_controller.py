from flask import render_template, request
import logging # Importar el módulo de logging estándar de Python

# Importaciones del Dominio
from ..domain.service import CTIExposureService
from ..domain.entities import CTIResult, InputDataError

# Configuración básica de logging (se puede mejorar en app.py)
logger = logging.getLogger(__name__)

class WebController:
    """
    [ADAPTADOR PRIMARIO]
    Controlador encargado de la interfaz web (HTTP Request/Response).
    Delega la lógica de negocio al CTIExposureService.
    """
    def __init__(self, service: CTIExposureService):
        # Inyección de Dependencia: El controlador recibe el servicio,
        # sin preocuparse por la implementación de la infraestructura.
        self.service: CTIExposureService = service

    def home(self):
        """
        Maneja la lógica GET (mostrar formulario) y POST (procesar consulta).
        Traduce el HTTP request a una llamada al Core y el resultado a un template.
        """
        result: CTIResult | None = None
        error_message: str | None = None
        
        if request.method == 'POST':
            # 1. Extracción y normalización mínima de la entrada HTTP
            input_data: str | None = request.form.get('input_data')
            
            # 2. Delegación y Manejo de Errores
            try:
                if input_data:
                    # El servicio de dominio espera el dato y maneja su propia validación
                    result = self.service.check_exposure_and_classify(input_data.strip())
                else:
                    # Si el campo está vacío, lo tratamos como error de entrada
                    raise InputDataError("El campo de consulta no puede estar vacío.")
            
            except InputDataError as e:
                # 🚨 Error del Dominio (Predecible y Controlado, ej. datos mal formados)
                # El controlador maneja este error mostrando un mensaje amigable.
                error_message = str(e)
            
            except Exception as e:
                # 🛑 Error Inesperado (Cualquier otra excepción: base de datos caída, error de código, etc.)
                # Se registra el error completo en el log del servidor y se muestra un mensaje genérico al usuario.
                logger.error(f"Error inesperado durante la ejecución del servicio CTI: {e}", exc_info=True)
                error_message = "Ocurrió un error inesperado en el core de seguridad. Intente nuevamente."
        
        # 3. Retorno de la Vista (Responsabilidad del Controlador)
        return render_template('query_form.html', result=result, error_message=error_message)

    # Nota: No agregamos métodos para otras rutas (ej. /results) aquí para mantener
    # la cohesión con la ruta principal '/', pero este es el lugar para ellos.