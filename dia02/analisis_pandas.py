import pandas as pd
import os

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta_csv = os.path.join(carpeta, "ventas.csv")

df = pd.read_csv("ventas.csv")
print(df)
print("---")
print(type(df))
print("---")
print(df.dtypes)

df["total"] = df["cantidad"] * df["precio_unitario"]
resumen = df.groupby("categoria")["total"].sum().sort_values(ascending=False)
print(resumen)

#filtrar y explorar

#solo ventas de electronica
electronica = df[df["categoria"] == "electronica"]
print(electronica)

#solo productos que vendieron mas de 500 en total
grnades = df[df["total"] > 500]
print(grnades)


#estadisticas basicas
print(df["total"].describe())

#guardar resumen en csv
resumen_df = resumen.reset_index()
resumen_df.columns = ["categoria", "total_vendido"]
resumen_df.to_csv(os.path.join(carpeta, "resumen.csv"), index=False)
print("Resumen guardado en resumen.csv")