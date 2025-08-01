# utils/prompt_builder.py

from utils.file_manager import load_txt

def build_prompt(prompt_path, variables):
    """
    Lee un template de prompt y reemplaza las llaves {variable} por su valor.
    variables: diccionario { 'variable': valor }
    """
    prompt_template = load_txt(prompt_path)
    return prompt_template.format(**variables)
