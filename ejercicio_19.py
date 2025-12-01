#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 09:35:06 2025

@author: jonathan

@description: Tomando como base el ejercicio
para generar la tabla de contingencia, hacer 
lo siguiente:
    - Incluir una función que calcule la 
    probabilidad condicional

Sobre la variable de sustituir_ia:
1. Probabilidad de sí, dado que la respuesta 
fue de un hombre. 
2. Probabilidad de no, dado que la respuesta 
fue de una mujer. 
"""
import pandas as pd

def prob_cond(c_t, val_A, val_B):
    # P(A|B) = P(AB) / P(B)
    # El evento B siempre va a 
    # corresponder a los primeros
    # valores de las tuplas
    p_ab = c_t[(val_B, val_A)]
    p_b = sum([v for k, v in c_t.items() 
               if k[0] == val_B])
    
    return p_ab / p_b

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

# Obtener tabla de contingencia
tabla = contingencia_tab(d_var['sexo'], 
                         d_var['sustituir_ia'])

# 1. Probabilidad de sí, dado que la respuesta 
# fue de un hombre. 
proba = prob_cond(tabla, 's', 'h')
print(f'P(s|h) = {proba:.2f}')
# 2. Probabilidad de no, dado que la respuesta 
# fue de una mujer. 
proba = prob_cond(tabla, 'n', 'm')
print(f'P(n|m) = {proba:.2f}')