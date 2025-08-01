import requests
import time
from utils.logger import get_logger

class RequirementsAI:
    def __init__(self, model_name="llama3:8b"):
        self.model_name = model_name
        self.url = "http://localhost:11434/api/generate"
        self.logger = get_logger()  # Usa el logger central

    def generar_requisitos(self, tipo, descripcion, ejemplo_estilo=None):
        prompt = f"Genera una lista de requisitos {tipo.lower()} para el siguiente software:\n{descripcion}\n"
        if ejemplo_estilo:
            prompt += f"Usa este estilo de ejemplo:\n{ejemplo_estilo}\n"
        prompt += "Clasifica los requisitos usando el método MOSCOW."
        data = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False
        }
        start_time = time.time()
        response = requests.post(self.url, json=data)
        elapsed = time.time() - start_time
        json_data = response.json()
        respuesta_texto = json_data.get("response", json_data)
        # Logging profesional
        self.logger.info(f"Tiempo IA: {elapsed:.2f} seg | Longitud prompt: {len(prompt)} | Prompt: {prompt[:80]}...")
        return respuesta_texto
