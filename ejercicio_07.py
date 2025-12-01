#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 08:34:57 2025

@author: jonathan

@description: Tomando como base el
ejercicio anterior:

Hacer una función que tome el Q1 y Q3,
imprima el IQR, la upper inner fence
(UIF), lower inner fence (LIF), el
whisker superior, el whisker inferior,
y los valores atípicos.

El whisker superior puede ser menor o
igual a UIF.

El whisker inferior puede ser mayor o
igual a LIF.
"""
import matplotlib.pyplot as plt
import pandas as pd

def outliers(values, q1, q3):
    iqr = q3 - q1
    uif = q3 + 1.5 * iqr
    lif = q1 - 1.5 * iqr
    
    print(f'IQR: {iqr:.2f}')
    print(f'UIF: {uif:.2f}')
    print(f'LIF: {lif:.2f}')
    
    # Whisker inferior y whisker
    # superior
    for v in values:
        if v >= lif:
            lw = v
            break
    for v in values[::-1]:
        if v <= uif:
            uw = v
            break
    
    print(f'Whisker inferior: {lw:.2f}')
    print(f'Whisker superior: {uw:.2f}')
    
    # Outliers
    outs = [v for v in values 
                if v<lw or v>uw]
    
    print(f'Outliers: {outs}')
    return 

def cuartil(values, q):
    n = len(values)
    p_q = q * (n-1) / 4
    
    p = int(p_q)
    val = values[p] + (p_q-p)*(values[p+1]-values[p]) 
    return val

def five_number_summary(values):
    # Mínimo y máximo
    mini = values[0]
    maxi = values[-1]
    
    # Q1, Q2, Q3
    q1 = cuartil(values, 1)
    q2 = cuartil(values, 2)
    q3 = cuartil(values, 3)
    return mini, q1, q2, q3, maxi

def resumen(df, var, w_d):
    values = df[var].tolist()
    
    # Ordenar values en forma
    # ascendente
    s_values = sorted(values)
    
    # Resumen de los cinco números
    fns = five_number_summary(s_values)
    
    print(f'Mínimo: {fns[0]:.2f}')
    print(f'Q1: {fns[1]:.2f}')
    print(f'Q2: {fns[2]:.2f}')
    print(f'Q3: {fns[3]:.2f}')
    print(f'Máximo: {fns[-1]:.2f}')
    
    # IQR, UIF, LIF, whiskers y 
    # outliers
    outliers(s_values, fns[1], fns[3])
    
    # Boxplot
    plt.figure()
    plt.boxplot(s_values)
    plt.title(f'Variable {var}')
    plt.ylabel(var)
    plt.savefig(w_d+f'{var}_boxplot.pdf')
    return

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Lista de variables
l_v = ['edad', 'altura', 'peso',
       'semestre']
# l_v = ['edad']

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')

# Edad
# Solo un valor atípico de 27 años,
# parte superior

# Altura
# No hay valores atípicos

# Peso
# Solo un valor atípico de 120 kg,
# parte superior

# Semestre
# No hay valores atípicos