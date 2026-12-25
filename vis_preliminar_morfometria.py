# Módulos y librerías
from preambulo import *
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# CARGAR DATOS (Sin filtración-limpieza previa)
predata = {}
for t in temperaturas:
    archivo = dir_origen["sem"] /  f"datos_{t.replace(' °C', '')}.csv"
    df = pd.read_csv(archivo)
    df["Temperatura"] = t
    predata[t] = df

# DESCRIPCIÓN DEL CONJUNTO
print("Descripción de los datos sin filtrar")
for temperatura, df in predata.items():
    print(f"\nTemperatura: {temperatura}")
    print(df["MinFeret"].describe())

# HISTOGRAMAS (Distribución de tamaños)
figura, ejes_figura = plt.subplots(2,2, figsize=(16/2.54, 16/2.54), constrained_layout=True)
for eje, (temperatura, serie) in zip(ejes_figura.flat, predata.items()):
    valores = serie["MinFeret"].dropna()
    kw = {"bins": np.arange(0, valores.max()+1, 10), "weights": np.ones(len(valores))*100/len(valores)}
    eje.hist(valores, **kw, color=ct[temperatura], label=temperatura, alpha=0.9)
    eje.set_xlabel("Diámetro mínimo de Feret (nm)")
    eje.set_ylabel("Frecuencia (%)")
    eje.legend(frameon=True)
    eje.set_xlim(0,250)
    eje.set_ylim(0,30)
plt.show()
