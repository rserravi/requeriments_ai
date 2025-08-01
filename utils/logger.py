import logging
import os

def get_logger(name="requirements_ai", log_file="llm_calls.log"):
    logger = logging.getLogger(name)
    # Evita añadir handlers duplicados si ya existe (por ejemplo en Jupyter)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        # Crea carpeta logs si quieres guardar el log en otra ruta (opcional)
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        fh = logging.FileHandler(log_file, encoding='utf-8')
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        logger.addHandler(fh)
    return logger
