#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 08:50:06 2025

@author: jonathan

@description: Tomando como base el ejercicio
para generar la tabla de contingencia entre un
par de variables, hacer lo siguiente:
    - Incluir la función que calcule el 
    coeficiente de correlación phi.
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

def coeff_phi(var1, var2):
    tabla = contingencia_tab(var1, var2)
    
    l_keys = sorted(list(tabla.keys()))
    
    n00 = tabla[l_keys[0]]
    n01 = tabla[l_keys[1]]
    n10 = tabla[l_keys[2]]
    n11 = tabla[l_keys[3]]
    
    n_1 = n11 + n01
    n_0 = n10 + n00
    n1_ = n11 + n10
    n0_ = n01 + n00
    
    num = (n11 * n00 - n10 * n01)
    den = (n_1 * n_0 * n1_ * n0_)**0.5
    
    return num/den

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
for i, v1 in enumerate(l_v[:-1]):
    for v2 in l_v[i+1:]:
        print('\nTabla de contingencia')
        print(f'{v1} y {v2}')
        print(contingencia_tab(d_var[v1], d_var[v2]))
        print(f'phi = {coeff_phi(d_var[v1], d_var[v2]):.2f}')

