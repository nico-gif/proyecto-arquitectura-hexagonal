from flask import Flask, jsonify
import logging # Configuración de Logging
from src.infrastructure.security_data_adapter import InMemorySecurityAdapter
from src.domain.service import CTIExposureService
# Importación de Controladores
from src.application.web_controller import WebController
from src.application.api_controller import APIController 

# Configuración básica de Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ----------------------------------------------------
# 💉 INYECCIÓN DE DEPENDENCIAS (Conexión de Capas)
# ----------------------------------------------------
# 1. Adaptadores
repo_adapter = InMemorySecurityAdapter()

# 2. Servicio de Dominio (Core)
cti_service = CTIExposureService(data_repo=repo_adapter)

# 3. Controladores (Adaptadores Primarios)
web_controller = WebController(service=cti_service)
api_controller = APIController(service=cti_service)

# ----------------------------------------------------
# --- RUTAS DE FLASK (Adaptadores Ligeros) ---
# ----------------------------------------------------

@app.route('/', methods=['GET', 'POST'])
def home():
    """Ruta Web: Delega a WebController."""
    return web_controller.home()

@app.route('/api/status', methods=['GET'])
def api_status():
    """Ruta de Salud."""
    return jsonify({"status": "online", "service": "RutCheck Pro CTI Gateway"}), 200

@app.route('/api/check_exposure', methods=['POST'])
def api_check_exposure():
    """Ruta API: Delega a APIController."""
    return api_controller.check_exposure()


if __name__ == '__main__':
    logger.info("Iniciando RutCheck Pro MVP (Arquitectura Hexagonal)...")
    app.run(debug=True)