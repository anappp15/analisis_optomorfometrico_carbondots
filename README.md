# AnalisisOptoMorfometricoCDs
[![DOI](https://zenodo.org/badge/github/1511621811.svg)](https://doi.org/10.5281/zenodo.25637964)

Este repositorio reporta la metodología y las rutinas de procesado de datos ópticos y morfométricos obtenidos a partir de la caracterización experimental de puntos de carbono (CDs).

## Organización
El repositorio consta de dos rutinas principales:
- ***analisis_absorbancia.py***: incluye el procesamiento de datos de absorbancia, generación de espectros (promedio y normalizados) y pruebas estadísticas (Kruskal-Wallis, Dunn).
- ***analisis_morfometria.py***: incluye el procesamiento de datos morfometricos, descriptores estadísticos (mediana, IQR), histograma de tamaños de partícula, Q-Q plot y pruebas estadísticas (Kruskal-Wallis, Dunn).

Además de archivos auxiliares:
- ***preambulo.py***: contiene la configuración de estilo y constantes globales para el resto de scripts.
- ***vis_aux_absorbancia.py***: script para la inspección selectiva de los espectros de absorción de las réplicas de una o más temperaturas de síntesis.
- ***vis_preliminar_morfometria.py***: script que permite visualizar la distribución de tamaños de partícula a partir de los datos crudos (sin filtrado mediante parámetros de exclusión de agregados).

Los datos empleados y las figuras generadas mediante las rutinas principales se almacenan en las carpetas  **Datos** y **Figuras**, respectivamente.

## Requerimientos
Para instalar las dependencias puedes ejecutar:
``` bash
pip install -r requirements.txt
```

## Licencia y citación
- El código fuente se distribuye bajo la licencia MIT.
- Los datos experimentales (Datos/) y las Figuras (Figuras/) están protegidos bajo la licencia Creative Commons Attribution 4.0 International (CC BY 4.0).
Si utilizas estos datos, figuras o rutinas en trabajos derivados, por favor cita este repositorio (https://doi.org/10.5281/zenodo.25637964)
