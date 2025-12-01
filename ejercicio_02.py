#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 08:13:21 2025

@author: jonathan

@description: Para la variable sexo, 
              calcular las frecuencias
              y porcentajes de cada 
              valor. Imprimir los 
              resultados en orden
              descendente por porcentaje.
              
              Además, generar un gráfico
              de pastel y uno de barras.
"""
import matplotlib.pyplot as plt
import pandas as pd

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Acceder a los valores de una columna
freq = df["sexo"].tolist()

# Convertir datos a minúsculas
freq = [val.lower().strip() 
        for val in freq]

# Frecuencias por diccionarios
d_f = {}
for v in freq:
    d_f[v] = d_f.get(v, 0) + 1

# Forma sencilla
l_p = []
for k, v in d_f.items():
    l_p.append((v/sum(d_f.values()), 
                v, k))

# Por comprensión de listas
l_p = [(v/sum(d_f.values()), v, k)
       for k, v in d_f.items()]

l_p.sort(reverse=True)
l_f = []
l_c = []
for p, f, c in l_p:
    print(f'{c} -> {p:.2f} -> {f}')
    # Recuperar la categoría y la
    # frecuencia
    l_f.append(f)
    l_c.append(c)

# Secuencia para crear un gráfico
# 1. Generar un lienzo
plt.figure()
# 2. Tipo de gráfico
plt.pie(l_f, labels=l_c)
# 3. Título
plt.title('Variable sexo')
# 4. Exportar la figura (opcional)
plt.savefig(w_d+'sexo_pie.pdf')

# Gráfico de barras
plt.figure()
plt.bar(l_c, l_f)
plt.title('Variable sexo')
plt.xlabel('Categorías')
plt.ylabel('Frecuencia')
plt.savefig(w_d+'sexo_bar.pdf')

######
# En análisis de datos hay dos partes
# principales.

# 1. Los cálculos que permiten 
# encontrar asociaciones, tendencias,
# patrones.
# 2. La interpretación de los cálculos.
# mediante un reporte, un resumen, o
# una aplicación externa.

# En la interpretación se puede 
# incluir hipótesis o especulaciones
# para tratar de explicar los datos.

# ¿Por qué tenemos porcentajes similares?
# 1. La recolección requería de
# recopilar la misma cantidad de 
# información de hombres y mujeres.

# 2. Las ingenierías cuentan con más
# hombres, pero las otras carreras
# compensan esta diferencia.

# 3. Mal captura de datos.

# La 2 se descarta porque solo
# tenemos un muestreo de la población.
# La 3 es sostenible por el hecho
# de que puede ser desconocido el
# proceso de captura.
# La 1 es sostenible siempre y cuando
# se conozca la forma de recopilación.
