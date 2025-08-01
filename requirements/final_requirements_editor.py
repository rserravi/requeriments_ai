# requirements/final_requirements_editor.py

from utils.file_manager import input_with_exit

def edit_final_requirements(final_lines, ai, build_prompt, ejemplo_estilo=None):
    """
    Permite al usuario editar la lista final de requisitos,
    analizar con IA, responder preguntas y mejorar la lista con la IA,
    en un bucle. Sale solo cuando el usuario introduce '/end'.
    """
    while True:
        print("\n=== REQUISITOS FINALES ACTUALES ===")
        for i, req in enumerate(final_lines, 1):
            print(f"{i}. {req}")

        print("\nOpciones:")
        print("  a    - Añadir requisito")
        print("  m    - Modificar requisito")
        print("  e    - Eliminar requisito")
        print("  ia   - Analizar y mejorar requisitos por IA")
        print("  /end - Finalizar y exportar\n")

        accion = input_with_exit("Selecciona opción (a/m/e/ia o /end): ").strip().lower()

        if accion == "/end":
            break
        elif accion in ["a", "añadir"]:
            nuevo = input_with_exit("Escribe el nuevo requisito: ").strip()
            if nuevo:
                final_lines.append(nuevo)
        elif accion in ["m", "modificar"]:
            idx = input_with_exit("Número de requisito a modificar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(final_lines):
                nuevo = input_with_exit("Nuevo texto para el requisito: ").strip()
                if nuevo:
                    final_lines[int(idx) - 1] = nuevo
            else:
                print("Número no válido.")
        elif accion in ["e", "eliminar"]:
            idx = input_with_exit("Número de requisito a eliminar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(final_lines):
                del final_lines[int(idx) - 1]
            else:
                print("Número no válido.")
        elif accion == "ia":
            lista_requisitos = "\n".join(final_lines)
            variables_analisis = {"lista_requisitos": lista_requisitos}
            prompt_analisis = build_prompt("prompts/analizar_requisitos.txt", variables_analisis)
            print("\nAnalizando requisitos finales con IA para detectar carencias o mejoras...")
            import requests
            import time
            data = {
                "model": ai.model_name,
                "prompt": prompt_analisis,
                "stream": False
            }
            start_time = time.time()
            response = requests.post(ai.url, json=data)
            elapsed = time.time() - start_time
            json_data = response.json()
            analisis_resultado = json_data.get("response", json_data)
            ai.logger.info(f"Tiempo IA (análisis requisitos): {elapsed:.2f} seg | Prompt: {prompt_analisis[:80]}...")
            print("\n=== ANÁLISIS DE CALIDAD Y PREGUNTAS DE MEJORA ===\n")
            print(analisis_resultado)

            # Extrae preguntas (líneas que acaben en '?')
            preguntas = [l.strip() for l in analisis_resultado.splitlines() if l.strip().endswith("?")]
            preguntas_y_respuestas = []
            if preguntas:
                print("\n--- Responde a las preguntas para mejorar los requisitos ---\n")
                for q in preguntas:
                    print(f"Pregunta: {q}")
                    r = input_with_exit("Tu respuesta (Enter para saltar): ").strip()
                    if r:
                        preguntas_y_respuestas.append(f"Pregunta: {q}\nRespuesta: {r}")
                if preguntas_y_respuestas:
                    # Construir el bloque de ejemplo si lo tienes
                    ejemplo_estilo_block = (
                        f'El estilo de redacción de los requisitos debe parecerse a este ejemplo:\n"""\n{ejemplo_estilo}\n"""\n'
                        if ejemplo_estilo else ""
                    )
                    variables_mejora = {
                        "lista_requisitos": lista_requisitos,
                        "preguntas_y_respuestas": "\n".join(preguntas_y_respuestas),
                        "ejemplo_estilo_block": ejemplo_estilo_block
                    }
                    prompt_mejora = build_prompt("prompts/mejorar_requisitos.txt", variables_mejora)
                    print("\nMejorando requisitos con IA en base a tus respuestas...")
                    data_mejora = {
                        "model": ai.model_name,
                        "prompt": prompt_mejora,
                        "stream": False
                    }
                    start_time = time.time()
                    response = requests.post(ai.url, json=data_mejora)
                    elapsed = time.time() - start_time
                    json_data = response.json()
                    nuevos_requisitos = json_data.get("response", json_data)
                    ai.logger.info(f"Tiempo IA (mejora requisitos): {elapsed:.2f} seg | Prompt: {prompt_mejora[:80]}...")
                    # Reemplaza la lista de requisitos actual
                    final_lines[:] = [line for line in nuevos_requisitos.splitlines() if line.strip()]
                    print("\nLista de requisitos mejorada generada por la IA.")
            else:
                print("\nNo se detectaron preguntas de mejora. Revisa el análisis para sugerencias generales.")
        else:
            print("Opción no reconocida.")

    return final_lines
