#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 09:09:42 2025

@author: jonathan

@description: Leer el archivo con los datos
de los estudiantes y para las variables
nominales (sexo, uso_ia, sustituir_ia):
    - Hacer una función para generar la
    tabla de contingencia entre cada
    par de variables.
    - Para la variable uso_ia transformar
    los valores a binario (s/n).
    
Todas las tablas de contingencia serán de
2x2
"""
import pandas as pd

def contingencia_tab(var1, var2):
    # Valores únicos en cada
    # variable
    v_v1 = set(var1)
    v_v2 = set(var2)
    
    # Inicializar frecuencias de todas
    # las posibles combinaciones con 0
    d_freq = {(a,b):0 for a in v_v1 
              for b in v_v2}
    
    # Contar las frecuencias/ocurrencias
    for x1, x2 in zip(var1, var2):
        d_freq[(x1, x2)] = d_freq.get((x1, x2), 0) + 1
    return d_freq

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes_procesado.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Variables a considerar
l_v = ['sexo', 'uso_ia', 'sustituir_ia']

# Un diccionario tipo (variable: [valores])
d_var = {v:df[v].tolist() for v in l_v}

# Convertir la variable 'uso_ia' a forma
# binaria
d_var['uso_ia'] = ['s' if v !='n' else v 
                   for v in d_var['uso_ia']]

# Combinaciones para generar las tablas 
# de contingencia
tablas_contingencia = {}
for i, v1 in enumerate(l_v[:-1]):
    for v2 in l_v[i+1:]:
        print('\nTabla de contingencia')
        print(f'{v1} y {v2}')
        print(contingencia_tab(d_var[v1], d_var[v2]))

