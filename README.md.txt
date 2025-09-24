🌳 Dashboard Histórico de Bosques, CO₂ y Clima - Sucre

by Ingeniero Samir Almanza

📌 Descripción

Este proyecto desarrolla un dashboard interactivo en Streamlit para analizar la evolución de:

🌲 Cobertura forestal (hectáreas)

🔥 Pérdida de bosque anual

💨 CO₂ almacenado

💰 Valor potencial de bonos de carbono

🌡️ Temperatura del aire y del suelo

en el departamento de Sucre, Colombia entre los años 2001 y 2023.

El sistema combina datos satelitales procesados en Google Earth Engine (GEE) con visualización interactiva en Python + Streamlit.

🛠️ Tecnologías utilizadas

Python (pandas, geopandas, plotly, folium, branca)

Streamlit (frontend interactivo)

Google Earth Engine (extracción de datos climáticos y forestales)


analisis_bonos_carbono_sucre/
│
├── data/
│   ├── Sucre_Forest_Climate_2001_2023.csv       # Dataset integrado (bosques, CO₂, clima)
│   └── boundaries/
│       └── sucre_municipios.json                # Límite geográfico de municipios
│
├── scripts/
│   ├── step13_build_historical_co2.py           # Script para generar dataset histórico
│   └── step14_dashboard_historico.py            # Dashboard principal (Streamlit)
│
├── requirements.txt                             # Dependencias del proyecto
└── README.md                                    # Documentación


▶️ Ejecución local

Clonar el repositorio:

git clone https://github.com/usuario/analisis_bonos_carbono_sucre.git
cd analisis_bonos_carbono_sucre


Crear entorno virtual (opcional pero recomendado):

python -m venv env
source env/bin/activate   # Linux / Mac
env\Scripts\activate      # Windows


Instalar dependencias:

pip install -r requirements.txt


Ejecutar el dashboard en Streamlit:

streamlit run scripts/step14_dashboard_historico.py


Abrir en el navegador:

http://localhost:8501

✨ Funcionalidades del Dashboard

KPIs Globales: estado de los bosques, pérdidas, CO₂ y valor de bonos.

Evolución histórica (2001–2023) con gráficos interactivos.

Ranking municipal por CO₂ almacenado.

Mapa dinámico de valor de bonos por municipio y año.

Comparador VS entre municipios para analizar tendencias.

Selector de tema (🌑 oscuro / ☀️ claro).
