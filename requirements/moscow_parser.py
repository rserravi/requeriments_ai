# requirements/moscow_parser.py

import re

def parse_moscow_response(text):
    """
    Parsea la respuesta estructurada en bloques: MUST, SHOULD, COULD, WONT.
    Devuelve un dict: { 'must': [..], 'should': [..], 'could': [..], 'wont': [..] }
    """
    # Patrones fijos para encabezados
    secciones = {
        'must': r'^MUST[:：]\s*$',
        'should': r'^SHOULD[:：]\s*$',
        'could': r'^COULD[:：]\s*$',
        'wont': r'^WONT[:：]\s*$'
    }
    moscow = {k: [] for k in secciones}
    actual = None

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        found_section = False
        for sec, pat in secciones.items():
            if re.match(pat, stripped, re.IGNORECASE):
                actual = sec
                found_section = True
                break
        if found_section:
            continue
        # Si estamos en sección válida y la línea empieza por número, es requisito
        if actual and re.match(r'^\d+[\.\)]\s*', stripped):
            req = re.sub(r'^\d+[\.\)]\s*', '', stripped)
            moscow[actual].append(req)
    return moscow
