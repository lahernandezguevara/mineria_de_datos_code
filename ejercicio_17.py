#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 08:30:50 2025

@author: jonathan

@description: Tomando como base el 
ejercicio previo, hacer lo siguiente:
    
- Estimar las proporciones de hombres
y mujeres que piensan que la IA los va
a sustituir.

- Estimar las proporciones de personas
que usan IA y piensan que la 
IA no los va a sustituir.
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
# for i, v1 in enumerate(l_v[:-1]):
#     for v2 in l_v[i+1:]:
#         print('\nTabla de contingencia')
#         print(f'{v1} y {v2}')
#         print(contingencia_tab(d_var[v1], d_var[v2]))

# 1. Mujeres y hombres que piensan que la
# IA los va a sustituir
tabla = contingencia_tab(d_var['sexo'], 
                         d_var['sustituir_ia'])

p_h_s = tabla[('h', 's')]
p_m_s = tabla[('m', 's')]

p_h = d_var['sexo'].count('h')
p_m = d_var['sexo'].count('m')

print('Porcentajes de hombres/mujeres')
print('que piensan que la IA los va a')
print('sustituir')
print(f'Hombres: {100*p_h_s/p_h:.2f}')
print(f'Mujeres: {100*p_m_s/p_m:.2f}')

# 2. Estimar las proporciones de 
# personas que usan IA y piensan que la 
# IA no los va a sustituir.
tabla = contingencia_tab(d_var['uso_ia'], 
                         d_var['sustituir_ia'])

p_s_n = tabla[('s', 'n')]
p_s = d_var['uso_ia'].count('s')
print('\nPorcentajes de personas')
print('que usan IA y piensan que la IA')
print('los va a sustituir')
print(f'Personas: {100*p_s_n/p_s:.2f}')