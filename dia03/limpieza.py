import pandas as pd
import os

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta_csv = os.path.join(carpeta, "ventas_sucias.csv")

df = pd.read_csv(ruta_csv)

print(df)
print("---")
print(df.info)
print("---")
print(df.isnull().sum())



#1. eliminar duplicado
df = df.drop_duplicates()
print("---")
print(f"Filas despues de eliminar duplicados: {len(df)}")


#2. normalizar categorias a miunusculas y sin espacios
df["categoria"] = df["categoria"].str.lower().str.strip()
df["fecha"] = df["fecha"].str.strip()


#3. ver como quedo
print(df["categoria"].unique())



#4.tratar valores faltantes
df["categoria"] = df["categoria"].fillna("sin categoria")
df["producto"] = df["producto"].fillna("sin producto")
df = df.dropna(subset=["precio_unitario"]) #fila sin precio no sirve


#5. corregir "cuatro" en cantidad
df["cantidad"] = df["cantidad"].replace("cuatro", 4)
df["cantidad"] = pd.to_numeric(df["cantidad"])

df = df.reset_index(drop=True)


#6. ver resultado final
print("---")
print(df)
print("---")
print(df.isnull().sum())


ruta_limpio = os.path.join(carpeta, "ventas_limpias.csv")
df.to_csv(ruta_limpio, index=False)
print("dataset limpio guardado en ventas_limpias.csv")