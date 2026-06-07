import csv

def CalcularPuntos(equipo):
    return equipo["ganados"] * 3 + equipo["empatados"] * 1

def liderTabla(equipos):
    if not equipos:
        return None
    for e in equipos:
        e["diferencia_goles"] = e["goles_favor"] - e["goles_contra"]
    lider = max(equipos, key=lambda e: (e["puntos"], e["diferencia_goles"]))
    return lider

equipos = []

with open("input/equiposChampions.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        fila["ganados"] = int(fila["ganados"])
        fila["empatados"] = int(fila["empatados"])
        fila["perdidos"] = int(fila["perdidos"])
        fila["goles_favor"] = int(fila["goles_favor"])
        fila["goles_contra"] = int(fila["goles_contra"])
        fila["puntos"] = CalcularPuntos(fila)
        equipos.append(fila)

lider = liderTabla(equipos)
print("   LÍDER DE LA TABLA")
print(f"Equipo: {lider['equipo']}")
print(f"Puntos: {lider['puntos']}")
print(f"Ganados: {lider['ganados']}, Empatados: {lider['empatados']}, Perdidos: {lider['perdidos']}")
print(f"Goles a favor: {lider['goles_favor']}, Goles en contra: {lider['goles_contra']}")
print(f"Diferencia de goles: {lider['goles_favor'] - lider['goles_contra']}")

equipos_ordenados = sorted(equipos, key=lambda e: (e["puntos"], e["diferencia_goles"]), reverse=True)

for i, e in enumerate(equipos_ordenados, start=1):
    e["posicion"] = i

with open("output/championsSalida.csv", "w", newline="", encoding="utf-8") as archivo:
    campos = ["posicion", "equipo", "ganados", "empatados", "perdidos",
              "goles_favor", "goles_contra", "puntos", "diferencia_goles"]
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    for equipo in equipos_ordenados:
        escritor.writerow(equipo)

print("\nEl archivo 'output/championsSalida.csv' se ha generado correctamente.\n\n")