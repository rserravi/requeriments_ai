# models/ai_llm.py

import requests
import time
from utils.logger import get_logger
from utils.prompt_builder import build_prompt

class RequirementsAI:
    def __init__(self, model_name="llama3:8b"):
        self.model_name = model_name
        self.url = "http://localhost:11434/api/generate"
        self.logger = get_logger()

    def generar_requisitos(self, tipo, descripcion, ejemplo_estilo=None):
        ejemplo_estilo_block = (
            f'El estilo de redacción de los requisitos debe parecerse a este ejemplo:\n"""\n{ejemplo_estilo}\n"""\n'
            if ejemplo_estilo else ""
        )
        variables = {
            "tipo": tipo,
            "descripcion": descripcion,
            "ejemplo_estilo_block": ejemplo_estilo_block
        }
        prompt = build_prompt("prompts/generar_moscow.txt", variables)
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
        self.logger.info(f"Tiempo IA: {elapsed:.2f} seg | Longitud prompt: {len(prompt)} | Prompt: {prompt[:80]}...")
        return respuesta_texto
