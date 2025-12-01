#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 08:27:42 2025

@author: jonathan

@description: Utilizando la tabla de contingencia,
hacer una función para calcular los valores 
esperados de cada celda de la tabla. Después, 
incluir el cálculo del chi-cuadrado.

E_ij = (total_r_i*total_c_j)/total_obs
"""
import pandas as pd
from scipy.stats import chi2

def exp_values(c_t):
    e_v = {}
    
    # Total de observaciones
    total_obs = sum(c_t.values())
    total_rc = {} # Guardar total de renglón
                  # o columna
    chi_cuadrado = 0
    for t in c_t:
        # Total renglón
        if t[0] in total_rc:
            t_r = total_rc[t[0]]
        else:
            t_r = sum(v for k, v in c_t.items() 
                  if k[0] == t[0])
            total_rc[t[0]] = t_r
          
        # Total columna
        if t[1] in total_rc:
            t_c = total_rc[t[1]]
        else:
            t_c = sum(v for k, v in c_t.items() 
                      if k[1] == t[1])
            total_rc[t[1]] = t_c
        # Valor esperado
        e_v[t] = (t_r*t_c) / total_obs
        
        # Valor observado
        o_v = c_t[t]
        chi_cuadrado += ((o_v - e_v[t])**2)/e_v[t]
        
        
    return e_v, chi_cuadrado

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

# Valores esperados
exp_vals, chi_val = exp_values(tabla)
# Grados de libertad 
df = 1
# Valor de alpha
alpha = 0.05
# Valor de referencia
ref = chi2.isf(alpha, df)

if chi_val > ref:
    print('Se rechaza H0')
    print('No existe dependencia')
else:
    print('Se acepta H0')
    print('Existe una dependencia')

