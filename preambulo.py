"""
Este módulo contiene configuraciones y constantes globales para el resto
de los scripts en del repositorio.
"""
# Módulos y librerías
from pathlib import Path
import seaborn as sns
import matplotlib.pyplot as plt

# Grupos (temperaturas) a analizar
temperaturas = ["150 °C", "200 °C", "250 °C", "300 °C"]

# Directorio raíz del proyecto
dir_raiz = Path(__file__).resolve().parent

# Direcciones de origen y destino
dir_origen = {
    "sem": dir_raiz / "Datos" / "Morfologia",
    "abs": dir_raiz / "Datos" / "Absorbancia"
    }
dir_destino = dir_raiz / "Figuras"

# Configuración global del estilo gráfico
sns.set_theme(style="ticks", context="paper")
plt.rcParams["font.family"] = "Arial"

# Paleta y diccionario de colores
colores = ["#ff1984", "#f3bf02", "#8bdb35", "#1f9cf5"]
ct = dict(zip(temperaturas, colores))
