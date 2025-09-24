import pandas as pd
import os

BASE_DIR = os.path.join(os.getcwd(), "data")
FILE = os.path.join(BASE_DIR, "Sucre_Forest_Climate_2001_2023.csv")

# Leer CSV integrado
df = pd.read_csv(FILE)

print("✅ Archivo cargado:", FILE)
print("\n🔹 Columnas disponibles:", df.columns.tolist())

# Primeras filas
print("\n🔹 Primeras filas:")
print(df.head())

# Rango de años
print("\n🔹 Rango de años:", df['year'].min(), "→", df['year'].max())

# Municipios
print("\n🔹 Número de municipios:", df['mpio_cnmbr'].nunique())
print("Ejemplo de municipios:", df['mpio_cnmbr'].unique()[:10])

# Totales y promedios por año
print("\n🔹 Resumen por año (sumatorias y promedios):")
summary = df.groupby("year").agg({
    "forest_ha": "sum",
    "loss_annual": "sum",
    "loss_acumulada": "sum",
    "co2_stored_t": "sum",
    "valor_bonos_usd": "sum",
    "temp_air_c": "mean",
    "temp_soil_c": "mean"
}).reset_index()

print(summary.head())

# Guardar resumen para revisión en Excel/CSV
summary.to_csv(os.path.join(BASE_DIR, "Resumen_Sucre_2001_2023.csv"), index=False)
print("\n📂 Resumen guardado en data/Resumen_Sucre_2001_2023.csv")
