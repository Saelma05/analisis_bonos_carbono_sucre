import pandas as pd
import os

# -----------------------------
# Configuración
BASE_DIR = os.path.join(os.getcwd(), "data")
HISTORY_FILE = os.path.join(BASE_DIR, "Sucre_Forest_History_2001_2023.csv")
AIR_FILE = os.path.join(BASE_DIR, "sucre_temp_air_municipios.csv")
SOIL_FILE = os.path.join(BASE_DIR, "sucre_temp_soil_municipios.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "Sucre_Forest_Climate_2001_2023.csv")

FACTOR_CO2 = 150  # tCO2 por ha
PRICE_USD = 10    # USD por tCO2

# -----------------------------
# Leer datasets
df_hist = pd.read_csv(HISTORY_FILE)[["mpio_cnmbr", "year", "forest_ha"]]
df_air = pd.read_csv(AIR_FILE)[["mpio_cnmbr", "year", "mean"]].rename(columns={"mean": "temp_air_c"})
df_soil = pd.read_csv(SOIL_FILE)[["mpio_cnmbr", "year", "mean"]].rename(columns={"mean": "temp_soil_c"})

# -----------------------------
# Calcular CO2 y valor bonos
df_hist["co2_stored_t"] = df_hist["forest_ha"] * FACTOR_CO2
df_hist["valor_bonos_usd"] = df_hist["co2_stored_t"] * PRICE_USD

# Ordenar por municipio y año
df_hist = df_hist.sort_values(["mpio_cnmbr", "year"])

# Calcular pérdida anual y acumulada
df_hist["loss_annual"] = df_hist.groupby("mpio_cnmbr")["forest_ha"].diff(-1) * -1  # pérdida positiva si forest_ha baja
df_hist["loss_annual"] = df_hist["loss_annual"].fillna(0)

df_hist["loss_acumulada"] = df_hist.groupby("mpio_cnmbr")["forest_ha"].transform(lambda x: x.iloc[0] - x)

# -----------------------------
# Merge con clima
df_final = df_hist.merge(df_air, on=["mpio_cnmbr", "year"], how="left")
df_final = df_final.merge(df_soil, on=["mpio_cnmbr", "year"], how="left")

# -----------------------------
# Guardar CSV final
df_final.to_csv(OUTPUT_FILE, index=False)

print(f"✅ Archivo generado: {OUTPUT_FILE}")
print(df_final.head())
