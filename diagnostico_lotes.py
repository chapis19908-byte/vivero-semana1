from lotes_semana1 import lotes
import statistics as st
import io
from contextlib import redirect_stdout

UMBRAL_GRANDE = 8000  # constantes globales
UMBRAL_MEDIANO = 5000


def obtener_especies(lotes):
    """Obtiene los nombres ordenados de las especies unicas de lotes"""
    especies = set()  # recuperar los valores unicos de especies
    for lote in lotes:
        especies.add(lote["especie"])  # guardar cada valor de especie hasta finalizar
    return sorted(especies)


def obtener_contenedores(lotes):
    """Obtiene la lista ordenada de los diferentes tipos de contedores en vivero"""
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


def calcular_mortalidad(bajas, produccion):
    """Porcentaje de mortalidad; None si no hay producción."""
    if produccion == 0:
        return None
    return round(bajas / produccion * 100, 2)


def mortalidad_global(lotes):
    """Mortalidad (%) de todo el vivero."""
    return calcular_mortalidad(total_bajas_planta(lotes), total_plantas(lotes))


def resumen_por_especie(lotes):
    """Resume por especie, en un solo recorrido: lotes, producción, bajas y mortalidad."""
    resumen = {}
    for lote in lotes:
        datos = resumen.setdefault(lote["especie"], {"lotes": 0, "produccion": 0, "bajas": 0})
        datos["lotes"] += 1
        datos["produccion"] += lote["produccion_inicial"]
        datos["bajas"] += lote["bajas"]

    for datos in resumen.values():
        datos["mortalidad"] = calcular_mortalidad(datos["bajas"], datos["produccion"])

    return resumen


def lotes_bajo(lotes, umbral=UMBRAL_MEDIANO):
    """Obtiene los lotes (completos) con producción menor al umbral"""
    return [lote for lote in lotes if lote["produccion_inicial"] < umbral]


def clasificar_por_tamano(produccion):
    """Clasifica los tamaños de lotes"""
    if produccion >= UMBRAL_GRANDE:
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
    """Obtiene los lotes (completos) grandes con tubete"""
    return [lote for lote in lotes
            if lote["produccion_inicial"] >= UMBRAL_GRANDE and lote["contenedor"] == "tubete"]


def obtener_producciones(lotes):
    """funcion que obtiene las producciones de lotes"""
    producciones = [lote["produccion_inicial"] for lote in lotes]
    return producciones


def estadisticas(lotes):
    """Calcula n, promedio, mediana y desviación estándar de las producciones.
    Los valores quedan en None si hay menos de 2 lotes."""
    cant_producidas = obtener_producciones(lotes)
    resultado = {"n": len(cant_producidas), "promedio": None, "mediana": None, "desv_est": None}
    if len(cant_producidas) < 2:
        return resultado

    resultado["promedio"] = round(st.mean(cant_producidas), 2)
    resultado["mediana"] = round(st.median(cant_producidas), 2)
    resultado["desv_est"] = round(st.stdev(cant_producidas), 2)
    return resultado


def lote_mayor(lotes):
    """Obtiene el lote (completo) con mayor producción; None si no hay lotes."""
    return max(lotes, key=lambda lote: lote["produccion_inicial"], default=None)


def lote_menor(lotes):
    """Obtiene el lote (completo) con menor producción; None si no hay lotes."""
    return min(lotes, key=lambda lote: lote["produccion_inicial"], default=None)


def agregar_mortalidad(lotes):
    """agrega un campo calculado de mortalidad"""
    con_mortalidad = [{**lote, "mortalidad": calcular_mortalidad(lote["bajas"], lote["produccion_inicial"])}
                      for lote in lotes]
    return con_mortalidad


def lotes_mortalidad_alta(lotes, umbral=8):
    """Obtiene los lotes (completos, con mortalidad) cuya mortalidad supera el umbral"""
    return [lote for lote in agregar_mortalidad(lotes)
            if lote["mortalidad"] is not None and lote["mortalidad"] > umbral]


def top_mortalidad(lotes, n=3):
    """top n de lotes (completos, con mortalidad) con mayor mortalidad"""
    con_mortalidad = [l for l in agregar_mortalidad(lotes) if l["mortalidad"] is not None]
    ordenados = sorted(con_mortalidad, key=lambda e: e["mortalidad"], reverse=True)
    return ordenados[:n]


def produccion_por_mes(lotes):
    """funcion que calcula la produccion por mes, ordenada por mes"""
    produccion_mes = {}
    for l in lotes:
        mes = l["fecha_produccion"][:7]
        produccion_mes[mes] = produccion_mes.get(mes, 0) + l["produccion_inicial"]
    return dict(sorted(produccion_mes.items()))


def imprimir_tabla_lotes(lotes):
    """Imprime la tabla de lotes con su mortalidad."""
    print("\n=== DETALLE POR LOTE ===")
    print(f"{'Código':<14}{'Especie':<11}{'Plantas':>9}{'Bajas':>7}{'Mort. %':>9}")
    print("-" * 50)
    for l in agregar_mortalidad(lotes):
        print(f"{l['codigo']:<14}{l['especie']:<11}{l['produccion_inicial']:>9,}"
              f"{l['bajas']:>7,}{formatear_numero(l['mortalidad'], '.2f'):>9}")


def estadisticas_por_especie(lotes):
    """Para cada especie: lotes, producción, bajas, mortalidad y estadísticas (promedio, mediana, desv. est.)."""
    resumen = resumen_por_especie(lotes)
    resultado = {}
    for especie in sorted(resumen):
        lotes_especie = [l for l in lotes if l["especie"] == especie]
        resultado[especie] = {**resumen[especie], **estadisticas(lotes_especie)}
    return resultado


def formatear_numero(valor, formato):
    """Aplica el formato al valor; devuelve '-' si el valor es None."""
    return "-" if valor is None else format(valor, formato)


def imprimir_tabla_especies(lotes):
    """Imprime la tabla de estadísticas por especie."""
    print("\n=== ESTADÍSTICAS POR ESPECIE ===")
    print(f"{'Especie':<11}{'Lotes':>6}{'Producción':>12}{'Bajas':>8}"
          f"{'Promedio':>11}{'Mediana':>11}{'Desv. est.':>12}{'Mort. %':>9}")
    print("-" * 80)
    for especie, e in estadisticas_por_especie(lotes).items():
        print(f"{especie:<11}{e['lotes']:>6}{e['produccion']:>12,}{e['bajas']:>8,}"
              f"{formatear_numero(e['promedio'], ',.2f'):>11}"
              f"{formatear_numero(e['mediana'], ',.2f'):>11}"
              f"{formatear_numero(e['desv_est'], ',.2f'):>12}"
              f"{formatear_numero(e['mortalidad'], '.2f'):>9}")


def estadisticas_globales(lotes):
    """Estadísticas de toda la producción: producción, bajas, mortalidad, promedio, mediana y desv. est."""
    produccion = total_plantas(lotes)
    bajas = total_bajas_planta(lotes)
    return {
        "produccion": produccion,
        "bajas": bajas,
        "mortalidad": calcular_mortalidad(bajas, produccion),
        **estadisticas(lotes),  # n, promedio, mediana, desv_est
    }


def imprimir_tabla_global(lotes):
    """Imprime la tabla de estadísticas globales: una fila por medición."""
    g = estadisticas_globales(lotes)
    filas = [
        ("Producción total", "produccion", ","),
        ("Bajas totales", "bajas", ","),
        ("Mortalidad %", "mortalidad", ".2f"),
        ("Promedio por lote", "promedio", ",.2f"),
        ("Mediana", "mediana", ",.2f"),
        ("Desv. estándar", "desv_est", ",.2f"),
    ]
    print("\n=== ESTADÍSTICAS GLOBALES ===")
    print(f"{'Medición':<20}{'Global':>11}")
    print("-" * 31)
    for etiqueta, clave, formato in filas:
        print(f"{etiqueta:<20}{formatear_numero(g[clave], formato):>11}")


def imprimir_reportes(lotes):
    """Imprime los reportes de lotes; aquí se eligen los campos a mostrar."""
    print("Especies existentes en el vivero:", obtener_especies(lotes))
    print("Contenedores existentes en el vivero:", obtener_contenedores(lotes))
    print("Lotes pequeños", {l["codigo"]: l["produccion_inicial"] for l in lotes_bajo(lotes)})
    print("Lotes bajo 3,000:", {l["codigo"]: l["produccion_inicial"] for l in lotes_bajo(lotes, umbral=3000)})
    print("clasificar por tamaño: ", contar_por_tamano(lotes))
    print("lotes grandes y en tubetes: ", [l["codigo"] for l in lotes_grandes_con_tubete(lotes)])
    menor = lote_menor(lotes)
    if menor is None:
        print("Lote con la producción inicial menor: sin lotes")
    else:
        print("Lote con la producción inicial menor:", (menor["codigo"], menor["produccion_inicial"]))
    mayor = lote_mayor(lotes)
    if mayor is None:
        print("Lote con la producción inicial mayor: sin lotes")
    else:
        print("Lote con la producción inicial mayor:", (mayor["codigo"], mayor["produccion_inicial"]))
    print("lotes con mortalidad > a 8%: ", {l["codigo"]: l["mortalidad"] for l in lotes_mortalidad_alta(lotes)})
    print("Top 3 mortalidad: ", [(l["codigo"], l["mortalidad"]) for l in top_mortalidad(lotes)])
    print("Produccion por mes: ", list(produccion_por_mes(lotes).items()))



if __name__ == "__main__":
    assert clasificar_por_tamano(8000) == "grande"
    assert clasificar_por_tamano(7999) == "mediano"
    assert clasificar_por_tamano(5000) == "mediano"
    assert clasificar_por_tamano(4999) == "pequeño"
    assert len(lotes_bajo(lotes, umbral=6000)) == 6
    assert mortalidad_global([]) is None
    assert lote_mayor(lotes)["codigo"] == "EUC-2026-001"
    assert estadisticas(lotes[:1])["promedio"] is None
    assert top_mortalidad(lotes)[0]["codigo"] == "ACA-2026-002"
    assert resumen_por_especie(lotes)["Teca"]["lotes"] == 3
    assert sum(r["produccion"] for r in resumen_por_especie(lotes).values()) == total_plantas(lotes)
    assert estadisticas_por_especie(lotes)["Acacia"]["mediana"] == 4250
    assert estadisticas_globales(lotes)["mortalidad"] == mortalidad_global(lotes)
    assert lote_mayor([]) is None
    assert lote_menor([]) is None
    salida = io.StringIO()
    with redirect_stdout(salida):  # lote con producción 0: imprime "-" en lugar de fallar
        imprimir_tabla_lotes([{**lotes[0], "produccion_inicial": 0, "bajas": 0}])
    assert salida.getvalue().rstrip().endswith("-")
    salida = io.StringIO()
    with redirect_stdout(salida):  # lista vacía: reporta "sin lotes" en lugar de fallar
        imprimir_reportes([])
    assert salida.getvalue().count("sin lotes") == 2

    imprimir_tabla_global(lotes)
    imprimir_tabla_lotes(lotes)
    imprimir_tabla_especies(lotes)
    imprimir_reportes(lotes)
