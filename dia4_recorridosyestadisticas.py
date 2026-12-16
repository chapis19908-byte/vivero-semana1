from entregas_dia4 import entregas
import statistics as st

def total_entregado (entregas):
    """función que calcula el total de entregas"""
    total = sum (e["cantidad"] for e in entregas)
    return total

def num_entregas (entregas):
    """funcion que calcula el número de entregas"""
    acumulado = 0
    for e in entregas:
        acumulado +=1
    return acumulado

def obtener_entregas(entregas):
    """Obtiene las entregas"""
    cantidades_entregadas = [e["cantidad"] for e in entregas]
    return cantidades_entregadas


def estadisticas(entregas):
    """calcula la mediana y el promedio de las entregas"""
    cant_entregadas = obtener_entregas(entregas)
    if not cant_entregadas:
        return None, None
    promedio = st.mean(cant_entregadas)
    mediana = st.median(cant_entregadas)
    return promedio, mediana

def entrega_max (entregas):
    """funcion que obtiene el lote más grande de entregas"""
    mayor=max(entregas, key=lambda e: e["cantidad"])
    return mayor["fecha"], mayor["codigo_lote"]

def entrega_min (entregas):
    menor=min(entregas, key=lambda e: e["cantidad"])
    return menor["codigo_lote"]

def por_destino (entregas):
    """funcion que obtiene lo entregado por destino"""
    produccion_por_destino = {}
    for e in entregas:
        destino = e["destino"]
        produccion_por_destino[destino] = produccion_por_destino.get(destino, 0) + e["cantidad"]
    return produccion_por_destino

def total_mes (mes):
    """funcion que calcula el total por mes"""
    mes = [e for e in entregas if e["fecha"].startswith(mes)]
    return sum(e["cantidad"] for e in mes)

def top3_entregas_mayores(entregas):
    """obtiene las 3 mayores entregas"""
    ordenados = sorted(entregas, key=lambda e: e["cantidad"], reverse=True)
    top_3 = ordenados[:3]
    resultado = [
        (e["codigo_lote"], e["cantidad"])
        for e in top_3
    ]

    return resultado

def acumulado_progresivo(entregas):
    """acumulado progresivo"""
    acumulado = 0
    for e in sorted(entregas, key=lambda e: e["fecha"]):
        acumulado += e["cantidad"]
    return (e["fecha"], acumulado)


"""  funcion que calcula la produccion por mes, ordenada por mes
    produccion_mes = {}
    for l in lotes:
        mes = l["fecha_produccion"][:7]
        produccion_mes[mes] = produccion_mes.get(mes, 0) + l["produccion_inicial"]
    return dict(sorted(produccion_mes.items()))"""

def total_entregado_por_codigo(entregas):
    """funcion que calcula el total de entregas por codigo_lote"""
    entregas_por_codigo = {}
    for e in entregas:
        codigo = e["codigo_lote"]
        entregas_por_codigo[codigo] = entregas_por_codigo.get(codigo, 0) + e["cantidad"]
    return entregas_por_codigo



def imprimir_reporte (entregas):
    print("Total de entregas: ", total_entregado(entregas))
    print("Num entregas: ", num_entregas(entregas))
    print("Promedio y mediana: ",estadisticas(entregas))
    print("Fecha y codigo del lote mayor: ",entrega_max (entregas))
    print("Codigo del lote menor:", entrega_min(entregas))
    print("Entregas por destino: ",por_destino(entregas))
    print("El total del mes de julio es:",total_mes("2026-07"))
    print("El total del mes de agosto es:", total_mes("2026-08"))
    print("Top 3 de entregas: ", top3_entregas_mayores(entregas))
    print("acumulado por fecha:", acumulado_progresivo(entregas))
    print("Entregas por codigo:", total_entregado_por_codigo(entregas))

if __name__ == "__main__":
    imprimir_reporte(entregas)