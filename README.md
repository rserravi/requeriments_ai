# Requirements AI

Asistente conversacional de IA para la creación y validación de requisitos funcionales y no funcionales en proyectos de software.

---

## Descripción

Requirements AI es una herramienta basada en inteligencia artificial para ayudar a analistas y equipos de software a **generar, editar y validar requisitos** de manera guiada y colaborativa.  
- Funciona inicialmente en consola (Python), con arquitectura preparada para evolucionar a interfaz web.
- El usuario elige tipo de requisitos, puede subir un ejemplo de estilo, y describe el software.
- El asistente IA genera una propuesta inicial, priorizada por el método MOSCOW.
- El usuario puede modificar, añadir o eliminar requisitos en ciclos sucesivos.
- Los requisitos finales pueden exportarse a Word y otros formatos.

---

## Requisitos previos

- macOS con Python 3.10 o superior
- [Visual Studio Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/)

---

## Configuración inicial (Sprint 0)

1. **Crear y activar entorno virtual**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
2. **Instalar dependencias iniciales**
    ```bash
    pip install requests python-docx
    ```
    Añade estas líneas a tu `requirements.txt`:
    ```
    requests
    python-docx
    ```
3. **Inicializar Git (opcional)**
    ```bash
    git init
    git add .
    git commit -m "Sprint 0: Estructura base y entorno virtual"
    ```
4. **Abrir proyecto en VS Code**
    ```bash
    code .
    ```
5. **Configura tu archivo `.gitignore`:**
    ```
    venv/
    __pycache__/
    *.pyc
    .DS_Store
    *.docx
    ```

---

## Próximos pasos

- Añadir la estructura de carpetas y archivos principales (Sprint 1)
- Integrar modelo IA local (Sprint 2)
- Desarrollar el flujo conversacional mínimo viable (Sprint 3)

---

## Autor

Ruben Serra
rserravi@gmail.com

---

## Licencia

MIT License (provisional, puede ajustarse según los objetivos del proyecto)