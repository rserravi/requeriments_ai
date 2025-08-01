# requirements/moscow_editor.py

from utils.file_manager import input_with_exit

def edit_moscow(moscow_dict):
    """
    Permite editar de forma interactiva un diccionario MOSCOW:
    - Seleccionar categoría (must/should/could/wont)
    - Añadir, modificar o eliminar requisitos en cada categoría
    - Salir cuando se desee
    """
    titulos = {
        "must": "Must-Have (Deben)",
        "should": "Should-Have (Deberían)",
        "could": "Could-Have (Podrían)",
        "wont": "Won't-Have (No necesitan)"
    }
    keys = list(titulos.keys())
    while True:
        print("\n=== Edición avanzada de MOSCOW ===")
        for idx, cat in enumerate(keys, 1):
            print(f"{idx}. {titulos[cat]} ({len(moscow_dict[cat])} requisitos)")
        print("0. Continuar (salir de la edición MOSCOW)")
        cat_sel = input_with_exit("\n¿Sobre qué grupo quieres operar? (1-4 o 0): ").strip()
        if cat_sel == "0" or cat_sel == "":
            break
        if not cat_sel.isdigit() or int(cat_sel) not in range(1, 5):
            print("Opción no válida.")
            continue
        cat = keys[int(cat_sel)-1]

        # Mostrar requisitos actuales en la categoría
        print(f"\n{titulos[cat]}:")
        if moscow_dict[cat]:
            for i, req in enumerate(moscow_dict[cat], 1):
                print(f"  {i}. {req}")
        else:
            print("  (Sin requisitos en este grupo)")

        accion = input_with_exit(
            "¿Qué deseas hacer? [a=añadir, m=modificar, e=eliminar, Enter=volver]: "
        ).strip().lower()
        if accion in ["a", "añadir"]:
            nuevo = input_with_exit("Escribe el nuevo requisito: ").strip()
            if nuevo:
                moscow_dict[cat].append(nuevo)
        elif accion in ["m", "modificar"]:
            idx = input_with_exit("Número de requisito a modificar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(moscow_dict[cat]):
                nuevo = input_with_exit("Nuevo texto para el requisito: ").strip()
                if nuevo:
                    moscow_dict[cat][int(idx) - 1] = nuevo
            else:
                print("Número no válido.")
        elif accion in ["e", "eliminar"]:
            idx = input_with_exit("Número de requisito a eliminar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(moscow_dict[cat]):
                del moscow_dict[cat][int(idx) - 1]
            else:
                print("Número no válido.")
        elif accion in ["", "v", "volver"]:
            continue
        else:
            print("Opción no reconocida.")
