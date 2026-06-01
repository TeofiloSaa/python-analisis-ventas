
import csv
totales ={}
with open("ventas.csv", "r") as archivo:
    lector = csv.DictReader(archivo)
    
    for fila in lector:
        total = int(fila["cantidad"]) * int(fila["precio_unitario"])
        if fila["categoria"] not in totales:
            totales[fila["categoria"]] = total
        else:
            totales[fila["categoria"]] += total
    print(totales)
    
totales_ordenados = sorted(totales.items(), key=lambda x: x[1], reverse=True)
total_general = sum(totales.values())

print("=== RESUMEN DE VENTAS ===")
for categoria, monto in totales_ordenados:
    print(f"{categoria}: ${monto}")
print(f"Total general: ${total_general}")
print("=" * 26)

with open("resumen.txt", "w") as salida:
    salida.write("=== RESUMEN DE VENTAS ===\n")
    for categoria, monto in totales_ordenados:
        salida.write(f"{categoria}: ${monto}\n")
    salida.write(f"Total general: ${total_general}\n")
    salida.write("=" * 26)