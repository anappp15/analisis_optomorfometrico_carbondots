# Módulos y librerías
from preambulo import *
from analisis_absorbancia import cargar_datos_absorbancia
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# CARGAR DATOS
datos, datos_totales = cargar_datos_absorbancia()

# FUNCIONES DE VISUALIZACIÓN
def graficar_temperatura(temperatura, tipo, ejes, error, datos):
    df = datos[datos["Temperatura"] == temperatura]
    ejes.set_xlabel("Longitud de onda (nm)")
    ejes.set_ylabel("Absorbancia (u.a.)")
    if tipo == "replicas":
        ejes.plot(df["longitud de onda"], df["Abs_1"], color=ct[temperatura])
        ejes.plot(df["longitud de onda"], df["Abs_2"], color=ct[temperatura])
        ejes.plot(df["longitud de onda"], df["Abs_3"], color=ct[temperatura], label=temperatura)
    if tipo == "promedio":
        ejes.plot(df["longitud de onda"], df["Abs_mean"], color=ct[temperatura], label=temperatura)
        if error:
            ejes.fill_between(df["longitud de onda"],
                            df["Abs_mean"] - df["Abs_std"],
                            df["Abs_mean"] + df["Abs_std"],
                            color = ct[temperatura],
                            alpha = 0.3,
                            linewidth = 0)
    if ejes.get_legend_handles_labels()[1]:
        ejes.legend(frameon=False)
    return ejes

def graficar_general(lista_temperaturas, tipo_datos, superposicion=True, mostrar_error=True):
    """
    Genera uno o múltiples gráficos de absorbancia vs longitud de onda.
    
    Parametros:
    ----------
        lista_temperaturas (list): Lista de una o más temperaturas.
        tipo_datos (str): "promedio" grafica la absorbancia promedio | "replicas" grafica la absorbancia de cada replica.
        superposicion (bool): [Opcional] True muestra las temperaturas superpuestas.
        mostrar_error (bool): [Opcional] True muestra la desviación estándar.
    
    Devuelve:
    ---------
        fig, ax: figura y ejes de matplotlib
    
    Nota:
    -----
        Las réplicas siempre se muestran superpuestas.
        La desviación estándar se muestra sólo para tipo_datos="promedio"
    """
    if superposicion:
        fig, ax = plt.subplots(figsize=(8/2.54, 8/2.54), constrained_layout=True)
        for t in lista_temperaturas:
            graficar_temperatura(temperatura=t, tipo=tipo_datos, ejes=ax, error=mostrar_error, datos=datos_totales)
    
    else:
        nr, nc = (1, len(lista_temperaturas)) if len(lista_temperaturas)<4 else (2,2)
        fig, ax = plt.subplots(nr,nc, figsize=(nc*8/2.54,nr*8/2.54), constrained_layout=True)
        ax = np.array(ax).ravel() # aplana
        for i, t in enumerate(lista_temperaturas):
            graficar_temperatura(temperatura=t, tipo=tipo_datos, ejes=ax[i], error=mostrar_error, datos=datos_totales)
    return fig, ax


# VISUALIZACIÓN
"""
Para visualizar las gráficas de absorbancia vs longitud de onda para una o más temperaturas utilice 
la función graficar_general(). En la descripción de la función se encuentra los parámetros que toma.
"""

figura, ejes_figura = graficar_general(["150 °C","200 °C", "250 °C", "300 °C"], "replicas", superposicion=False)
plt.show()
