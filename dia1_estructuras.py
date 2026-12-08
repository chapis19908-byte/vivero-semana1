# variables
nombre_vivero="Vivero Harmony"
capacidad_charola = int(108)
germinacion=float(80)
lote_activo = True
print(nombre_vivero, capacidad_charola, germinacion, lote_activo)
# imprimir los tipos de cada variable
print(type(nombre_vivero,))
print(type(capacidad_charola,))
print(type(germinacion,))
print(type(lote_activo,))

#lista
especies = ["Eucalipto", "Teca", "Gmelina"]
especies.append("Acacia") #agrega un elemento a la lista en la ultima posicion
print(especies[1]) #imprime el elemento de la lista en esa posicion
print(especies[-1]) #imprime el ultimo elemento de la lista agregado
print(especies) #imprime los elementos de la lista
print(len(especies)) #imprime la cantidad de elementos en la lista

#tupla
print ("temario tuplas")
charola=("charola", 54, "cavidades")
tipo, cantidad, unidad = charola
charola_completas=1200//cantidad #divide enteros
print(charola_completas)
plantas_solas=1200%cantidad  #da como resultado el residuo
print(plantas_solas)

#set
capturados=["EUC-001", "TEC-002", "EUC-001", "MEL-003", "TEC-002", "ACA-004"]
unicos=set(capturados) #toma unicamente los valores unicos, dejando solo 1 de cada uno

duplicados=len(capturados)-len(unicos) #calcula la cantidad de elementos duplicados
print("MEL-003" in unicos) #BUSCA SI "MEl-003" aparece en unicos
print(unicos)
print(duplicados)
print(len(unicos))

#diccionario
lote= {"especie": "Eucalipto", "cantidad": 8500, "contenedor": "tubete", "bajas": 340}
print(lote)
existencias=lote["cantidad"]-lote["bajas"]
mortalidad=(lote["bajas"]/lote["cantidad"])*100
print(existencias)
print(round(mortalidad,2),"%")
