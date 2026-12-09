def calcular_charolas(plantas, cavidades=54):
    """Devuelve la cantidad de charolas completas y sobrantes"""
    completas=plantas//cavidades
    sobrantes=plantas%cavidades
    return completas,sobrantes

completas, sobrantes = calcular_charolas(5000) #se desempaca el resultado
print("Charolas completas:",completas)
print("Sobrantes:",sobrantes)

def calcular_mortalidad(bajas, produccion):
    """calcula la mortalidad de la planta"""
    if produccion==0:
        return None
    else:
        return round(bajas / produccion*100,2)
print(calcular_mortalidad(10, 0))

def litros_solucion(n_charolas, ml_por_charola=250):
    """calcula litros de solucion nutritiva necesarias"""
    solucion_nutritiva=(n_charolas*ml_por_charola)/1000
    return solucion_nutritiva
print(litros_solucion(40,300))

def plan_de_siembra(plantas):
    """calcula solucion nutritiva con base a la cantidad de planta"""
    completas, sobrantes = calcular_charolas(plantas)
    if sobrantes >0:
        litros_necesarios = litros_solucion(completas) + litros_solucion(1)
        return completas, sobrantes, litros_necesarios
    else:
        litros_necesarios = litros_solucion(completas)
        return completas, sobrantes, litros_necesarios




def main():
    print("Plan de siembra")
    completas, sobrantes, litros_necesarios = plan_de_siembra(1200)
    print("charolas del plan:", completas)
    print("sobrantes del plan:", sobrantes)
    print("litros del plan:", litros_necesarios)
if __name__ == "__main__":
    main()
    assert calcular_charolas(5000) == (92,32)
    assert calcular_mortalidad(10, 0) is None