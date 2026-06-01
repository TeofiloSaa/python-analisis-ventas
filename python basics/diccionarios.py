#bloque 1 - diccionarios a fondo
ventas = {
    "electronica": 150000,
    "ropa": 8500,
    "alimentos": 12300
}

#acceder
print(ventas["electronica"])

#agregar y modificar
ventas["juguetes"] = 4200
ventas["ropa"] = 9000

#iterar - esto lo voy a usar todo el tiempo
for categoria, monto in ventas.items():
    print(f"{categoria}: {monto}")
    
#diccionario de diccionarios - asi vienen los datos reales
productos ={
    "p001": {"nombre": "laptop", "Precio": 1200, "stock": 5},
    "p002": {"nombre": "Mouse", "Precio": 25, "stock": 100},
    "p003": {"nombre": "Teclado", "Precio": 45, "stock": 80},
}

print(productos["p001"]["Precio"])

#Mini ejercicio rápido: Sin mirar arriba, escribí una función que reciba el diccionario productos y devuelva el nombre del producto más caro.

def P_caro(producto:dict):
    valor_grande = 0
    Nombre = ""
    for i , n in producto.items():
        valor = n["Precio"]
        nombre_p = n["nombre"]
        if valor > valor_grande:
            valor_grande = valor
            Nombre = nombre_p
    return Nombre
        
        
print(f"el producro mas caro es: {P_caro(productos)}")





#bloque 2 - manejo de errores
#sin manejo de errores - esto explota
ventas = {"electronica": 15000}
#print(ventas["ropa"]) #keyError

#con manejo de errores - esto es codigo profesional
try:
    print(ventas["ropa"])
except KeyError:
    print("esta categoria no existe")
    
#el metodo seguro para diccionarios
print(ventas.get("ropa", 0))#devuelve 0 si no existe
