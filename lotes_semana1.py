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



print("Datos del primer lote:", lotes[0])
print("Datos del ultimo lote:", lotes[-1])

especies = set() #recuperar los valores unicos de especies
contenedores = set()
for lote in lotes:
    especies.add(lote["especie"]) #guardar cada valor de especie hasta finalizar
    contenedores.add(lote["contenedor"])  # imprime la cantidad de contenedores

print("Especies disponibles en este lote:", sorted(especies)) #imprime cuales son las especies unicas en la lista-diccionario

print("Tipos de contenedores", sorted(contenedores))
print(f"Total de contenedores: {len(contenedores)}")


totalproduccion = 0 #declaro la variable inicial y su valor inicial
bajas_totales = 0
for lote in lotes:
    totalproduccion += lote["produccion_inicial"] #va calculando el total de produccion
    bajas_totales += lote["bajas"]

plantasdisponibles=totalproduccion-bajas_totales

print(f"Total de especies: {len(especies)}") #imprime la cantidad total de especies
print("cantidad de lotes en el diccionario:", len(lotes))
print(f"Total produccion: {totalproduccion}")
print(f"Total bajas: {bajas_totales}")
print("Plantas disponibles: ", plantasdisponibles)

#Indicadores (supervivencia y mortalidad)
supervivencia=(plantasdisponibles/totalproduccion)*100
mortalidad=(bajas_totales/totalproduccion)*100

print(f"Mortalidad: {mortalidad:.2f}")
print(f"Supervivencia: {supervivencia:.2f}")

print("Total de planta por especie:")

conteo_especies = {}

for lote in lotes:
    especie = lote["especie"]

    if especie in conteo_especies:
        conteo_especies[especie] += 1
    else:
        conteo_especies[especie] = 1

for especie, cantidad in conteo_especies.items():
    print(f"{especie}: {cantidad} lotes")

bajo_5000 = {lote["codigo"]: lote["produccion_inicial"] for lote in lotes if lote["produccion_inicial"] < 5000}
print("lotes por debajo de 5,000:", bajo_5000)

# clasificacion por tamaño; grande >8000, mediano 5,000 a 7,999, chico <5000
conteo_tam_lotes = {"Grande":0, "Mediano":0, "Pequeño":0} #inicializa un diccionario [clave:valor]

print(conteo_tam_lotes)
for lote in lotes:
    produccion = lote["produccion_inicial"]
    if produccion > 8000:
        conteo_tam_lotes["Grande"] += 1
    elif produccion >= 5000:
        conteo_tam_lotes["Mediano"] += 1
    else:
        conteo_tam_lotes["Pequeño"] += 1
print("tamaños", conteo_tam_lotes)

#recupera todos los codigos que cumplen la condicion produccion inical >8000 y contenedor = tubete
tubeteygrande = {lote["codigo"] for lote in lotes if lote["produccion_inicial"] >8000 and lote["contenedor"]=="tubete" }
print(tubeteygrande)