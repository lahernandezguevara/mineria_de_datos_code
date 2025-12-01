#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 09:10:28 2025

@author: jonathan

@description: Tomando como base el
ejercicio anterior, incluir el cálculo
del promedio (media aritmética).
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
    
    # Media aritmética
    avg = sum(s_values) / len(s_values)
    print(f'Media: {avg:.2f}')
    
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

# La mediana es el centro geométrico,
# necesito saber la posición para 
# encontrar su valor.

# La media es el centro aritmético,
# solo necesito sumar y dividir para
# encontrarlo.

# Tanto media como mediana tienen el
# mismo propósito: encontrar un valor
# típico o esperado que describa todo
# el conjunto de datos.

# ¿Cuál es su diferencia?
# La media es más sensible a los 
# valores atípicos.

# Upper Inner Fence: UIF
# Lower Inner Fence: LIF
