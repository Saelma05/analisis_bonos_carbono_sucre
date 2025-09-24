# ============================================================
# 🌳 Dashboard Histórico de Bosques, CO₂ y Clima - Sucre
# by Ingeniero Samir Almanza
# ============================================================

import pandas as pd
import geopandas as gpd
import folium
from folium.features import GeoJsonTooltip
from streamlit_folium import st_folium
import streamlit as st
import os
import plotly.express as px
import branca.colormap as cm

st.set_page_config(layout="wide")
st.title("🌳 Dashboard Histórico de Bosques, CO₂ y Clima - Sucre")

# -----------------------------
# Archivos
BASE_DIR = os.path.join(os.getcwd(), "data")
DATA_FILE = os.path.join(BASE_DIR, "Sucre_Forest_Climate_2001_2023.csv")
SHP_JSON = os.path.join(BASE_DIR, "boundaries", "sucre_municipios.json")

# -----------------------------
# Leer dataset principal
df = pd.read_csv(DATA_FILE)
municipios = sorted(df["mpio_cnmbr"].unique())
last_year = df["year"].max()

# -----------------------------
# KPIs Globales (último año)
df_last = df[df["year"] == last_year]
kpi1 = df_last["forest_ha"].sum()
kpi2 = df_last["loss_annual"].sum()
kpi3 = df_last["co2_stored_t"].sum()
kpi4 = df_last["valor_bonos_usd"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("🌲 Bosque total (ha)", f"{kpi1:,.0f}")
col2.metric("🔥 Pérdida anual (ha)", f"{kpi2:,.0f}")
col3.metric("💨 CO₂ almacenado (t)", f"{kpi3:,.0f}")
col4.metric("💰 Valor bonos (USD)", f"${kpi4:,.0f}")

# -----------------------------
# Gráficos históricos globales
st.subheader("📊 Evolución histórica global (2001–2023)")

df_global = df.groupby("year").agg({
    "forest_ha": "sum",
    "loss_annual": "sum",
    "co2_stored_t": "sum",
    "valor_bonos_usd": "sum",
    "temp_air_c": "mean",
    "temp_soil_c": "mean"
}).reset_index()

fig_forest = px.line(df_global, x="year", y="forest_ha", markers=True,
                     title="Área de bosque total en Sucre")
st.plotly_chart(fig_forest, use_container_width=True)

fig_loss = px.line(df_global, x="year", y="loss_annual", markers=True,
                   title="Pérdida anual de bosque en Sucre")
st.plotly_chart(fig_loss, use_container_width=True)

fig_co2 = px.line(df_global, x="year", y="co2_stored_t", markers=True,
                  title="CO₂ almacenado total en Sucre")
st.plotly_chart(fig_co2, use_container_width=True)

fig_valor = px.line(df_global, x="year", y="valor_bonos_usd", markers=True,
                    title="Valor potencial de bonos en Sucre (USD)")
st.plotly_chart(fig_valor, use_container_width=True)

fig_temp = px.line(df_global, x="year", y=["temp_air_c", "temp_soil_c"], markers=True,
                   title="Temperaturas medias en Sucre (aire y suelo)")
st.plotly_chart(fig_temp, use_container_width=True)

# -----------------------------
# Ranking de municipios (último año)
st.subheader(f"🏆 Ranking municipal - {last_year}")

df_rank = df_last.sort_values(by="co2_stored_t", ascending=False)

fig_rank = px.bar(df_rank, x="mpio_cnmbr", y="co2_stored_t", text="co2_stored_t",
                  labels={"mpio_cnmbr": "Municipio", "co2_stored_t": "CO₂ almacenado (t)"},
                  title=f"Ranking de CO₂ almacenado - {last_year}")
st.plotly_chart(fig_rank, use_container_width=True)

# -----------------------------
# Mapa interactivo (dinámico por año)
st.subheader("🗺️ Mapa interactivo de Valor de Bonos")

year_map = st.selectbox("Seleccione el año para visualizar en el mapa", sorted(df["year"].unique()))
df_map = df[df["year"] == year_map]

if os.path.exists(SHP_JSON):
    gdf = gpd.read_file(SHP_JSON)
    gdf = gdf.merge(df_map, on="mpio_cnmbr", how="left")

    min_val = gdf["valor_bonos_usd"].min()
    max_val = gdf["valor_bonos_usd"].max()

    colormap = cm.LinearColormap(
        colors=["#f7fcf5", "#c7e9c0", "#74c476", "#238b45"],
        vmin=min_val, vmax=max_val,
        caption=f"Valor de Bonos (USD) - {year_map}"
    )

    tooltip = GeoJsonTooltip(
        fields=["mpio_cnmbr", "forest_ha", "loss_annual", "co2_stored_t", "valor_bonos_usd"],
        aliases=["Municipio:", "Bosque (ha):", "Pérdida anual (ha):", "CO₂ almacenado (t):", "Valor bonos (USD):"],
        localize=True, sticky=True
    )

    def style_function(feature):
        value = feature["properties"]["valor_bonos_usd"]
        return {
            "fillColor": colormap(value) if value is not None else "gray",
            "color": "black", "weight": 0.5, "fillOpacity": 0.7
        }

    m = folium.Map(location=[9.3, -75.4], zoom_start=8)
    folium.GeoJson(gdf, style_function=style_function, tooltip=tooltip).add_to(m)
    colormap.add_to(m)
    st_data = st_folium(m, width=700, height=500)
else:
    st.warning("⚠️ No se encontró el archivo de límites municipales (sucre_municipios.json)")

# -----------------------------
# Comparación entre municipios (VS)
st.subheader("⚖️ Comparación entre municipios")

col1, col2 = st.columns(2)
mpio_a = col1.selectbox("Seleccione Municipio A", municipios, key="mpio_a")
mpio_b = col2.selectbox("Seleccione Municipio B", municipios, key="mpio_b")

df_a = df[df["mpio_cnmbr"] == mpio_a]
df_b = df[df["mpio_cnmbr"] == mpio_b]

if not df_a.empty and not df_b.empty:
    df_vs = pd.concat([
        df_a.assign(municipio=mpio_a),
        df_b.assign(municipio=mpio_b)
    ])

    variables_vs = {
        "forest_ha": "Área de bosque (ha)",
        "loss_annual": "Pérdida anual (ha)",
        "co2_stored_t": "CO₂ almacenado (t)",
        "valor_bonos_usd": "Valor de bonos (USD)",
        "temp_air_c": "Temperatura aire (°C)",
        "temp_soil_c": "Temperatura suelo (°C)"
    }

    for var, label in variables_vs.items():
        fig_vs = px.line(
            df_vs, x="year", y=var, color="municipio", markers=True,
            title=f"Comparación de {label} entre {mpio_a} y {mpio_b}",
            labels={var: label, "year": "Año"}
        )
        st.plotly_chart(fig_vs, use_container_width=True)

# ============================================================
# 🎨 Selector de Tema + Footer
# ============================================================
theme = st.radio("🎨 Seleccione un tema de visualización:", ["🌑 Oscuro", "☀️ Claro"], horizontal=True)

if theme == "🌑 Oscuro":
    css = """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a, #1e293b, #334155);
        color: #e2e8f0;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    h1, h2, h3, h4, h5, h6 { color: #f1f5f9; }
    .stMetric {
        background-color: #1e293b !important;
        border-radius: 12px; padding: 15px;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.4);
    }
    .footer { text-align: center; font-size: 15px; color: #94a3b8; margin-top: 40px; }
    .footer:hover { color: #38bdf8; font-weight: bold; transition: 0.3s; }
    </style>
    """
else:  # ☀️ Claro
    css = """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fdfdfd, #f9fafb, #eef2ff);
        color: #1e293b;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    h1, h2, h3, h4, h5, h6 { color: #1e3a8a; }
    .stMetric {
        background-color: #e0f2fe !important;
        border-radius: 12px; padding: 15px;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.2);
        color: #1e293b;
    }
    .footer { text-align: center; font-size: 15px; color: #475569; margin-top: 40px; }
    .footer:hover { color: #1d4ed8; font-weight: bold; transition: 0.3s; }
    </style>
    """

st.markdown(css, unsafe_allow_html=True)

# Footer
st.markdown('<div class="footer">by Ingeniero Samir Almanza</div>', unsafe_allow_html=True)
