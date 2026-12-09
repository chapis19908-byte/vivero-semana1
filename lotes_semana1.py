"""
Vivero Analytics - Semana 1
Datos simulados de lotes forestales para el proyecto semanal.
Importa esta lista desde tu programa:  from lotes_semana1 import lotes
"""

lotes = [
    {"codigo": "EUC-2026-001", "especie": "Eucalipto", "fecha_produccion": "2026-01-15", "produccion_inicial": 12000, "contenedor": "tubete", "bajas": 540},
    {"codigo": "EUC-2026-002", "especie": "Eucalipto", "fecha_produccion": "2026-02-03", "produccion_inicial": 9800, "contenedor": "tubete", "bajas": 610},
    {"codigo": "EUC-2026-003", "especie": "Eucalipto", "fecha_produccion": "2026-03-20", "produccion_inicial": 4500, "contenedor": "charola", "bajas": 395},
    {"codigo": "TEC-2026-001", "especie": "Teca", "fecha_produccion": "2026-01-22", "produccion_inicial": 6500, "contenedor": "charola", "bajas": 210},
    {"codigo": "TEC-2026-002", "especie": "Teca", "fecha_produccion": "2026-04-10", "produccion_inicial": 3200, "contenedor": "charola", "bajas": 290},
    {"codigo": "MEL-2026-001", "especie": "Melina", "fecha_produccion": "2026-02-14", "produccion_inicial": 7400, "contenedor": "tubete", "bajas": 180},
    {"codigo": "MEL-2026-002", "especie": "Melina", "fecha_produccion": "2026-03-05", "produccion_inicial": 4800, "contenedor": "tubete", "bajas": 520},
    {"codigo": "MEL-2026-003", "especie": "Melina", "fecha_produccion": "2026-05-12", "produccion_inicial": 8900, "contenedor": "charola", "bajas": 265},
    {"codigo": "ACA-2026-001", "especie": "Acacia", "fecha_produccion": "2026-01-30", "produccion_inicial": 5600, "contenedor": "tubete", "bajas": 150},
    {"codigo": "ACA-2026-002", "especie": "Acacia", "fecha_produccion": "2026-04-25", "produccion_inicial": 2900, "contenedor": "charola", "bajas": 340},
    {"codigo": "EUC-2026-004", "especie": "Eucalipto", "fecha_produccion": "2026-06-08", "produccion_inicial": 10500, "contenedor": "tubete", "bajas": 420},
    {"codigo": "TEC-2026-003", "especie": "Teca", "fecha_produccion": "2026-06-18", "produccion_inicial": 5100, "contenedor": "charola", "bajas": 130},
]

UMBRAL_GRANDE = 8000 #constantes globales
UMBRAL_MEDIANO = 5000

def obtener_especies(lotes):
    """Obtiene los nombres de las especies unicas de lotes"""
    especies = set()  # recuperar los valores unicos de especies
    for lote in lotes:
        especies.add(lote["especie"])  # guardar cada valor de especie hasta finalizar
    return sorted(especies)

def obtener_contenedores(lotes):
    """Obtiene los diferentes tipos de contedores en vivero"""
    contenedores = set()
    for lote in lotes:
        contenedores.add(lote["contenedor"])
    return sorted(contenedores)

def total_plantas(lotes):
    """Obtiene el total de producción"""
    total_produccion = 0
    for lote in lotes:
        total_produccion += lote["produccion_inicial"]
    return total_produccion

def total_bajas_planta(lotes):
    """Obtiene el total de bajas de planta"""
    total_bajas = 0
    for lote in lotes:
        total_bajas += lote["bajas"]
    return total_bajas

def mortalidad_global(lotes):
    """Obtiene el total de mortalidad"""
    mortalidad = round((total_bajas_planta(lotes)/total_plantas(lotes))*100,2)
    return mortalidad

def contar_por_especies (lotes):
    """Obtiene cuantos codigos hay por especie"""
    conteo_especies = {}

    for lote in lotes:
        especie = lote["especie"]

        if especie in conteo_especies:
            conteo_especies[especie] += 1
        else:
            conteo_especies[especie] = 1

    return conteo_especies


def lotes_bajo (lotes):
    """Obtiene los lotes con baja producción <5000"""
    bajo_5000 = {lote["codigo"]: lote["produccion_inicial"] for lote in lotes if lote["produccion_inicial"] < UMBRAL_MEDIANO}
    return bajo_5000

def clasificar_por_tamano(produccion):
    """Clasifica los tamaños de lotes"""
    if produccion>= UMBRAL_GRANDE:
        return "grande"
    elif produccion >= UMBRAL_MEDIANO:
        return "mediano"
    return "pequeño"

def contar_por_tamano(lotes):
    """cuenta los lotes por tamaño"""
    conteo = {"grande": 0, "mediano": 0, "pequeño": 0}
    for lote in lotes:
        tamano = clasificar_por_tamano(lote["produccion_inicial"])
        conteo[tamano] += 1
    return conteo

def lotes_grandes_con_tubete(lotes):
    """Obtiene los lotes grandes con tubete"""
    codigos = []
    for lote in lotes:
        if (lote["produccion_inicial"] >= UMBRAL_GRANDE and lote["contenedor"]== "tubete"):
            codigos.append(lote["codigo"])
    return codigos



def imprimir_reportes(lotes):
    """Imprime los reportes de lotes"""
    print("Especies existentes en el vivero:", obtener_especies(lotes))
    print("Contenedores existentes en el vivero:", obtener_contenedores(lotes))
    print("Total de producción:", total_plantas(lotes))
    print("Total de bajas de planta:", total_bajas_planta(lotes))
    print ("Mortalidad global de lotes %:", mortalidad_global(lotes))
    print("Cantidad de códigos por especie:", contar_por_especies(lotes))
    print("Lotes pequeños", lotes_bajo(lotes))
    print("clasificar por tamaño: ", contar_por_tamano(lotes))
    print("lotes grandes y en tubetes: ", lotes_grandes_con_tubete(lotes))

if __name__ == "__main__":
    assert clasificar_por_tamano(8000) == "grande"
    assert clasificar_por_tamano(7999) == "mediano"
    assert clasificar_por_tamano(5000) == "mediano"
    assert clasificar_por_tamano(4999) == "pequeño"
    imprimir_reportes(lotes)