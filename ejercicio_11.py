#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 08:19:32 2025

@author: jonathan

@description: Tomando como base el
ejercicio previo.

Hacer una función que tome una lista
de datos ordenada y la separe en
n bins (n es definida por el usuario)

Encontrar y regresar los límites 
inferiores y superiores de cada bin.

Esta función se llama dentro de la 
función resumen().
"""
import matplotlib.pyplot as plt
import pandas as pd

def get_bins(values, n_bins=5):
    # 1. Rango
    mini = values[0]
    maxi = values[-1]
    rango = maxi - mini
    
    # 2. Tamaño de bins
    size = rango / n_bins
    
    # 3. Límites inf. y sup.
    lim_bins = []
    l_inf = mini
    l_sup = mini + size
    
    # Forma 1
    # for i in range(n_bins):
    #     l_temp = (l_inf, l_sup)
    #     lim_bins.append(l_temp)        
    #     l_inf = l_sup
    #     l_sup += size 
    
    # # Forma 2
    # lim_bins = [(mini+i*size, mini+(1+i)*size) 
    #             for i in range(n_bins)]
    
    lim_bins = [(l_inf+i*size, l_sup+i*size) 
                for i in range(n_bins)]
    return lim_bins

def var_std(values):
    n = len(values)
    avg = sum(values) / len(values)
    var = 0
    for val in values:
        var += (val - avg)**2
    var /= (n-1)
    
    # var = [(val - avg)**2 for val in values]
    # var = sum(var) / (n-1)
    
    std = var**0.5
    return var, std

def trimm_data(values, p=10):
    n = len(values)
    k = int(p*n / 100)
    return values[k:n-k]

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
    # s_values = trimm_data(sorted(values),
    #                       p=5)
    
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
    
    # Desviación estándar y C. V.
    _, std = var_std(s_values)
    cv = std / avg
    print(f'Desviación estándar: {std:.2f}')
    print(f'C. V.: {cv:.2f}')
    
    # Bins para generar histograma
    l_bins = get_bins(s_values, n_bins=10)
    print(l_bins)
    # Boxplot
    # plt.figure()
    # plt.boxplot(s_values)
    # plt.title(f'Variable {var}')
    # plt.ylabel(var)
    # plt.savefig(w_d+f'{var}_boxplot.pdf')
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
