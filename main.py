from models.ai_llm import RequirementsAI
from requirements.moscow_parser import parse_moscow_response
from requirements.moscow_editor import edit_moscow
from requirements.final_requirements_editor import edit_final_requirements
from exporters.word_exporter import export_to_word
from utils.file_manager import load_txt, input_with_exit
from utils.prompt_builder import build_prompt
import requests
import time

def main():
    print("=== Requirements AI ===\n")
    print("En cualquier momento, escribe /esc para salir del programa.\n")
    ai = RequirementsAI()

    # 1. Selección de tipo de requisito
    tipo_raw = input_with_exit("¿Tipo de requisitos? (F=Funcionales, NF=No funcionales, [Enter]=Ambos): ").strip().upper()
    if tipo_raw == "F":
        tipo = "Funcionales"
    elif tipo_raw == "NF":
        tipo = "No funcionales"
    else:
        tipo = "Ambos"

    # 2. Ejemplo de estilo opcional
    uso_ejemplo = input_with_exit("¿Quieres subir un ejemplo de requisito en .txt? (s/n, [Enter]=No): ").strip().lower()
    ejemplo_estilo = None
    if uso_ejemplo == "s":
        path = input_with_exit("Ruta al archivo .txt: ").strip()
        try:
            ejemplo_estilo = load_txt(path)
        except Exception as e:
            print(f"No se pudo cargar el ejemplo: {e}")
            ejemplo_estilo = None
    else:
        ejemplo_estilo = None

    # 3. Descripción del software (multilínea)
    print("Introduce la descripción del software (pulsa Enter para nueva línea, escribe /fin y Enter para terminar):")
    descripcion_lines = []
    while True:
        line = input_with_exit()
        if line.strip() == "/fin":
            break
        descripcion_lines.append(line)
    descripcion = "\n".join(descripcion_lines)

    # 4. Primera llamada IA: Generación inicial MOSCOW
    print("\nGenerando lista MOSCOW con IA. Esto puede tardar unos segundos...")
    requisitos_ia = ai.generar_requisitos(tipo, descripcion, ejemplo_estilo)

    print("\n=== Respuesta IA cruda (Moscow) ===")
    print(requisitos_ia)  # Para depuración

    # 5. Parseo robusto del MOSCOW
    moscow_dict = parse_moscow_response(requisitos_ia)
    if not any(moscow_dict.values()):
        print("⚠️  La IA no ha generado requisitos reconocibles en formato MOSCOW.")
        return

    # 6. Edición avanzada de MOSCOW
    edit_moscow(moscow_dict)

    # 7. Confirmar generación de requisitos finales
    finaliza = input_with_exit("\n¿Validas la lista MOSCOW y quieres generar los requisitos finales? (s/n, [Enter]=No): ").strip().lower()
    if finaliza == "s":
        ejemplo_estilo_block = (
            f'El estilo de redacción de los requisitos debe parecerse a este ejemplo:\n"""\n{ejemplo_estilo}\n"""\n'
            if ejemplo_estilo else ""
        )
        variables = {
            "tipo": tipo,
            "ejemplo_estilo_block": ejemplo_estilo_block,
            "must_list": "\n".join([f"- {req}" for req in moscow_dict["must"]]),
            "should_list": "\n".join([f"- {req}" for req in moscow_dict["should"]]),
            "could_list": "\n".join([f"- {req}" for req in moscow_dict["could"]]),
            "wont_list": "\n".join([f"- {req}" for req in moscow_dict["wont"]]),
        }
        prompt_reqs = build_prompt("prompts/generar_requisitos.txt", variables)
        print("\nGenerando requisitos finales en formato estándar con IA...")

        # Segunda llamada IA para requisitos finales
        data = {
            "model": ai.model_name,
            "prompt": prompt_reqs,
            "stream": False
        }
        start_time = time.time()
        response = requests.post(ai.url, json=data)
        elapsed = time.time() - start_time
        json_data = response.json()
        requisitos_finales = json_data.get("response", json_data)
        ai.logger.info(f"Tiempo IA (requisitos finales): {elapsed:.2f} seg | Prompt: {prompt_reqs[:80]}...")

        # 8. Edición y mejora iterativa de requisitos finales (pasa ejemplo_estilo)
        final_lines = [line for line in requisitos_finales.splitlines() if line.strip()]
        final_lines = edit_final_requirements(final_lines, ai, build_prompt, ejemplo_estilo)

        # 9. Exportación final en el formato elegido
        print("\n¿Quieres exportar estos requisitos finales?")
        print("  1 - Word (.docx)")
        print("  2 - Markdown (.md)")
        print("  3 - Texto plano (.txt)")
        print("  0 - No exportar")
        exporta = input_with_exit("Selecciona opción (1/2/3/0): ").strip()

        if exporta == "1":
            nombre_archivo = input_with_exit("Nombre del archivo Word (ej: requisitos.docx, [Enter]=requisitos.docx): ").strip()
            if not nombre_archivo:
                nombre_archivo = "requisitos.docx"
            export_to_word([f"{i}. {req.strip()}" for i, req in enumerate(final_lines, 1)], nombre_archivo)
            print(f"Requisitos exportados como {nombre_archivo}")

        elif exporta == "2":
            nombre_archivo = input_with_exit("Nombre del archivo Markdown (ej: requisitos.md, [Enter]=requisitos.md): ").strip()
            if not nombre_archivo:
                nombre_archivo = "requisitos.md"
            with open(nombre_archivo, "w", encoding="utf-8") as f:
                f.write("# Requisitos\n\n")
                for i, req in enumerate(final_lines, 1):
                    f.write(f"{i}. {req.strip()}\n")
            print(f"Requisitos exportados como {nombre_archivo}")

        elif exporta == "3":
            nombre_archivo = input_with_exit("Nombre del archivo de texto (ej: requisitos.txt, [Enter]=requisitos.txt): ").strip()
            if not nombre_archivo:
                nombre_archivo = "requisitos.txt"
            with open(nombre_archivo, "w", encoding="utf-8") as f:
                for i, req in enumerate(final_lines, 1):
                    f.write(f"{i}. {req.strip()}\n")
            print(f"Requisitos exportados como {nombre_archivo}")

        else:
            print("Exportación cancelada.")
    else:
        print("No se ha generado la lista final de requisitos. El usuario puede seguir editando MOSCOW o salir.")

if __name__ == "__main__":
    main()
