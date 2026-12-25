# Módulos y librerías
from preambulo import *
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import scikit_posthocs as sp

# 00 - PREPARACIÓN DE LOS DATOS (Lectura y agrupación)
def cargar_datos_absorbancia():
    datos = {}
    datos_totales = pd.DataFrame()
    for t in temperaturas:
        # Recopilación de réplicas
        replicas = []
        for i in range(1,4):
            archivo = dir_origen["abs"] / f"{t.replace(' °C', '')}M{i}.CSV"
            df = pd.read_csv(archivo, skiprows=17, encoding="cp437")
            df.columns = ["longitud de onda", f"Abs_{i}"]
            replicas.append(df)
        dft = pd.concat([r.set_index("longitud de onda") for r in replicas], axis=1).reset_index()
        # Agregar columnas
        dft["Abs_mean"] = dft[[f"Abs_{i}" for i in range(1,4)]].mean(axis=1)
        dft["Abs_std"] = dft[[f"Abs_{i}" for i in range(1,4)]].std(axis=1)
        dft["Temperatura"] = t
        dft["Temperatura_num"] = int(t.replace(" °C", ""))
        # Depositar-guardar datos
        datos[t] = dft
        datos_totales = pd.concat([datos_totales,dft], ignore_index=True)
    return datos, datos_totales

datos, datos_totales = cargar_datos_absorbancia()

# 01 - ESPECTROS DE ABSORCIÓN PROMEDIO Y DESVIACIÓN ESTÁNDAR
def espectro(temperatura, eje):
    dt = datos[temperatura]
    eje.plot(dt["longitud de onda"], dt["Abs_mean"], linewidth=1.5, color=ct[temperatura], label=temperatura)
    eje.fill_between(dt["longitud de onda"],
                     dt["Abs_mean"] - dt["Abs_std"],
                     dt["Abs_mean"] + dt["Abs_std"],
                     color=ct[temperatura],
                     alpha=0.3,
                     linewidth=0)
    eje.set_ylabel("Absorbancia (u.a.)")
    eje.set_xlabel("Longitud de onda (nm)")
    eje.legend(frameon=False)
    return eje
'''
fig01a, ax01a = plt.subplots(1,1, figsize=(8/2.54,8/2.54), constrained_layout=True)
for t in temperaturas:
    ax01a = espectro(t, ax01a)
fig01a.savefig(dir_destino / "01a_espectros_promedio.png", dpi=300)
plt.show()
'''

# 02 - ESPECTROS NORMALIZADOS
def espectro_normalizado(temperatura, eje):
    dt = datos[temperatura]
    dt["Abs_normalizada"] = dt["Abs_mean"] / dt["Abs_mean"].max()
    eje.plot(dt["longitud de onda"], dt["Abs_normalizada"], linewidth=1.5, color=ct[temperatura], label=temperatura)
    eje.set_ylabel("Absorbancia normalizada")
    eje.set_xlabel("Longitud de onda (nm)")
    eje.legend(frameon=False)
    return eje
'''
fig02a, ax02a = plt.subplots(1,1, figsize=(8/2.54,8/2.54), constrained_layout=True)
for t in temperaturas:
    ax02a = espectro_normalizado(t, ax02a)
fig02a.savefig(dir_destino / "02a_espectros_normalizados.png", dpi=300)
plt.show()
'''

# 03 - ABSORBANCIA PROMEDIO MÁX. (Comparacion visual entre temperaturas)
selectos = {i : datos_totales[datos_totales["longitud de onda"] == i].copy() for i in [230,248,260]}

def graficar_barras(serie, eje, lo):
    eje.errorbar(serie["Temperatura_num"],
                 serie["Abs_mean"],
                 yerr=serie["Abs_std"],
                 fmt='.',
                 color='black',
                 markerfacecolor='red',
                 markeredgecolor='red',
                 capsize=5,
                 capthick=1,
                 linewidth=1,
                 markersize=6,
                 label=r"$\lambda$"+f" = {lo} nm")
    eje.plot(serie["Temperatura_num"], serie["Abs_mean"], color='gray', linewidth=1, linestyle='--')
    eje.set_xlabel("Temperatura (°C)")
    eje.set_xlim(125,325)
    eje.set_ylim(0.5,3.5)
    eje.grid(True, linestyle='-', alpha=0.3)
    eje.legend(frameon=True)
    return eje
'''
fig03a, ax03a = plt.subplots(1,3, figsize=(16/2.54, 8/2.54), constrained_layout=True, sharex=True, sharey=True)
for eje, (num_lo, df) in zip(ax03a.flat, selectos.items()):
    graficar_barras(df, eje, num_lo)
fig03a.savefig(dir_destino / "03a_evolucion_termica_peak.png", dpi=300)
plt.show()
'''

# 04 - PRUEBA KRUSKAL-WALLIS (en λ = 248 nm)
datos248 = (selectos[248].melt(id_vars=["Temperatura", "longitud de onda"],
                               value_vars=["Abs_1","Abs_2","Abs_3"],
                               var_name="Replica",
                               value_name="Absorbancia"))

grupos = [datos248[datos248["Temperatura"]==t]["Absorbancia"] for t in temperaturas]
H, p = stats.kruskal(*grupos)
print("Resultados de la prueba Kruskal-Wallis:\n")
print(f"H: {H:.4f} \np: {p:.4f}")

# 05 - COMPARACIONES DUNN
resultado_dunn = sp.posthoc_dunn(datos248, val_col="Absorbancia", group_col="Temperatura", p_adjust="bonferroni")
print("Resultados de la prueba Dunn:")
print(resultado_dunn)

# 06 - TAMAÑO DEL EFECTO
n = len(datos248)
epsilon_cuadrada = H / (n - 1)
print(f"epsilon cuadrada: {epsilon_cuadrada:.4f}")
