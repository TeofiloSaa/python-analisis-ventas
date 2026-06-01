import pandas as pd
import matplotlib.pyplot as plt
import os

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta_csv = os.path.join(carpeta, "ventas_limpias.csv")


df = pd.read_csv(ruta_csv)
df["total"] = df["cantidad"] * df["precio_unitario"]

print(df)
print("---")
print(df["total"].describe())

#Grafico 1 - Total vendido por categoria (barras):
ventas_categoria = df.groupby("categoria")["total"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(ventas_categoria.index, ventas_categoria.values, color=["#2196F3", "#4CAF50", "#FF9800", "#9C27B0"])
plt.title("total vendido por categoria")
plt.xlabel("Categoria")
plt.ylabel("Total ($)")
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafico1_categorias.png"))
plt.show()
print("Grafico 1 guardado")

# Gráfico 2 - Distribución de totales por producto (horizontal)
ventas_producto = df.groupby("producto")["total"].sum().sort_values()

plt.figure(figsize=(8, 5))
plt.barh(ventas_producto.index, ventas_producto.values, color="#2196F3")
plt.title("Total vendido por producto")
plt.xlabel("Total ($)")
plt.ylabel("Producto")
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafico2_productos.png"))
plt.show()
print("Gráfico 2 guardado")


#grafico 3 - precio unitario vs total vendido(dispersion)
plt.figure(figsize=(8, 5))
plt.scatter(df["precio_unitario"], df["total"], color="#2196F3", s=100)

for i, row in df.iterrows():
    plt.annotate(row["producto"], (row["precio_unitario"], row["total"]), textcoords="offset points", xytext = (5, 5), fontsize=8)

plt.title("Precio unitario vs Total vendido")
plt.xlabel("Precio unitario ($)")
plt.ylabel("Total vendido ($)")
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafico3_dispersion.png"))
plt.show()
print("Grafico 3 guardado")