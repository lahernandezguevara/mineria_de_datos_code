#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 25 09:02:15 2025

@author: jonathan

@description: Leer los datos recolectados
              y para la variable sexo 
              (tipo nominal) calcular
              las frecuencias y porcentajes
              de cada categoría.
"""
import pandas as pd

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Acceder a los valores de una columna
freq = df["sexo"].tolist()

# Convertir datos a minúsculas
freq = [val.lower().strip() for val in freq]

# Sabemos que solo hay dos valores
# posibles: h o m.
count_h = freq.count('h')
count_m = freq.count('m')

print(f"Hay {count_h} hombres -> {count_h/len(freq):.2f}")
print(f"Hay {count_m} mujeres -> {count_m/len(freq):.2f}")

# Segunda forma:
# Por conjuntos
unique = list(set(freq))
l_count = [freq.count(i) 
           for i in unique]

for v, f in zip(unique, l_count):
    print(f'Hay {f} {v} -> {(f)/sum(l_count):.2f}')

# Tercer forma:
# Por diccionarios
d_f = {}
for v in freq:
    d_f[v] = d_f.get(v, 0) + 1

for k, v in d_f.items():
    print(f'Hay {v} {k} -> {v/sum(d_f.values()):.2f}')