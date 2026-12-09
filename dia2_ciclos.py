lecturas = [("CH-01", 35), ("CH-02", 52), ("CH-03", 78), ("CH-04", 41),
            ("CH-05", 29), ("CH-06", 66), ("CH-07", 73), ("CH-08", 38)]

# humedad < 40 = seco; >40 <70 = optimo, >=70 = saturado;

conteo = {"seco": 0, "óptimo": 0, "saturado": 0} #Crea el diccionario que cuenta la cantidad de veces de charolas que hay en cada estado
for codigo, humedad in lecturas: #recorre toda la lista diccionario
    if humedad<40:
        print(codigo, humedad,"% " "seco")
        conteo["seco"]+=1
    elif humedad<=70:
        print(codigo, humedad,"% " "óptimo")
        conteo["óptimo"]+=1
    else:
        print(codigo, humedad,"% " "saturado")
        conteo["saturado"]+=1

print(conteo)
charolasriego = [codigo for codigo, humedad in lecturas if humedad < 40] #desempaqueta la tupla y extrae codigos que cumplen la condicion
print("Estas charolas necesitan riego: ", charolasriego)

charolasoptimas=[]
for codigo, humedad in lecturas:
    if 40 < humedad < 70:
        charolasoptimas.append((codigo, humedad)) #va agregando las charolas y la humedad que cumplen con la condicion

print("Estas charolas tienen el riego adecuado: ",charolasoptimas)

humedad = 29
riegos = 0
while humedad < 40:
    humedad += 4
    riegos += 1
print(f"Se necesitaron {riegos} riegos")
print ("Humedad final:", humedad)

for codigo,humedad in lecturas:
    if humedad < 70:
        continue
    if humedad >= 70:
        print("Primer charola saturada:", codigo)
        break