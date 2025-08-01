# utils/file_manager.py

def load_txt(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def input_with_exit(prompt=""):
    """
    Input estándar. Si el usuario escribe /esc, /salir o /exit, el programa termina.
    También se puede salir con Ctrl+C o Ctrl+D.
    """
    try:
        text = input(prompt)
        if text.strip().lower() in ["/esc", "/salir", "/exit"]:
            print("\nSalida del programa solicitada.")
            exit(0)
        return text
    except (KeyboardInterrupt, EOFError):
        print("\n\nSalida del programa solicitada (Ctrl+C/Ctrl+D).")
        exit(0)
