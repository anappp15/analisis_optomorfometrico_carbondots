# Módulos y librerías
from preambulo import *
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import scikit_posthocs as sp

# 00 - PREPARACIÓN DE LOS DATOS (Lectura y filtrado)
def cargar_datos_morfometria(tamax=100):
    datos = {}
    datos_totales = pd.DataFrame()
    for t in temperaturas:
        archivo = dir_origen["sem"] /  f"datos_{t.replace(' °C', '')}.csv"
        df = pd.read_csv(archivo)
        df = df[(df["Circ."]>=0.3) &
                (df["Solidity"]>=0.75) &
                (df["MinFeret"]>=1) &
                (df["MinFeret"]<=tamax)]
        df["Temperatura"] = t
        datos[t] = df
        datos_totales = pd.concat([datos_totales, df], ignore_index=True)
    return datos, datos_totales

datos, datos_totales = cargar_datos_morfometria()

# 01 - EXPLORACIÓN PRELIMINAR DE LOS DATOS
'''
print("Exploración preliminar de los datos")
for temperatura, df in datos.items():
    print(f"\nTemperatura: {temperatura}")
    print(df["MinFeret"].describe())
'''

# 02 - DESCRIPTORES ESTADÍSTICOS
def resumen_estadistico(grupo_datos):
    valores = grupo_datos["MinFeret"].dropna()
    q25, q75 = valores.quantile([0.25,0.75])
    return {"n":len(valores), "mediana":f"{valores.median():.2f}", "q25":f"{q25:.2f}", "q75":f"{q75:.2f}", "iqr":f"{q75-q25:.2f}"}
'''
for temperatura, grupo_datos in datos.items(): 
    print(f"\nTemperatura: {temperatura}")
    print(resumen_estadistico(grupo_datos))
'''

# 03 - HISTOGRAMAS (Distribución de tamaños)
def graficar_histograma(temperatura, eje, grupo_datos):
    valores = grupo_datos["MinFeret"].dropna()
    kwa = {"bins": np.arange(0, 101, 10), "weights": np.ones(len(valores))*100/len(valores)}
    kwb = {"color":ct[temperatura], "label":temperatura}
    eje.hist(valores, **kwa, **kwb, alpha=0.9)
    eje.set_xlabel("Diámetro mínimo de Feret (nm)")
    eje.set_ylabel("Frecuencia (%)")
    eje.legend(frameon=True)
    eje.set_ylim(0,35)
    return eje
'''
fig03m, ax03m = plt.subplots(2, 2, figsize=(16/2.54,16/2.54), constrained_layout=True)
for eje, (temperatura, grupo_datos) in zip(ax03m.flat, datos.items()):
    graficar_histograma(temperatura, eje, grupo_datos)
fig03m.savefig(dir_destino / "03m_histogramas.png", dpi=300)
plt.show()
'''

# 04 - DIAGNÓSTICO VISUAL (Q-Q Plot)
def graficar_qqplot(temperatura, eje, grupo_datos):
    valores = grupo_datos["MinFeret"].dropna()
    (osm, osr), (pendiente, intercepto, r) = stats.probplot(valores, dist="norm")
    eje.scatter(osm, osr, color=ct[temperatura], edgecolor="gray", linewidth=0.025, s=10, label=temperatura)
    eje.plot(osm, pendiente * osm + intercepto, color="black", linewidth=1.5)
    eje.set_xlabel("Cuantiles teóricos")
    eje.set_ylabel("Cuantiles observados (nm)")
    eje.legend(frameon=True)
    return eje
'''
fig04m, ax04m = plt.subplots(2,2,figsize=(16/2.54, 16/2.54), constrained_layout=True)
for eje, (temperatura, grupo_datos) in zip(ax04m.flat, datos.items()):
    graficar_qqplot(temperatura, eje, grupo_datos)
fig04m.savefig(dir_destino / "04m_qqplot.png", dpi=300)
plt.show()
'''

# 05 -PRUEBA KRUSKAL-WALLIS
grupos = [valores["MinFeret"] for valores in datos.values()]
H, p = stats.kruskal(*grupos)
print("Resultados de la prueba Kruskal-Wallis:\n")
print(f"H: {H:.4f} \np: {p:.4f}")

# 06 - COMPARACIONES DUNN
resultado_dunn = sp.posthoc_dunn(datos_totales, val_col="MinFeret", group_col="Temperatura", p_adjust="bonferroni")
print("Resultados de la prueba Dunn:")
print(resultado_dunn)

# 07 - TAMAÑO DEL EFECTO
n = len(datos_totales)
epsilon_cuadrada = H / (n - 1)
print(f"epsilon cuadrada: {epsilon_cuadrada:.4f}")
