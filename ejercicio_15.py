#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 08:15:36 2025

@author: jonathan

@description: Calcular el coeficiente
de correlación de Pearson entre cada
par de variables numéricas:
    - edad
    - peso
    - altura
    - semestre

Incluir el gráfico de dispersión
correspondiente.
"""
import matplotlib.pyplot as plt
import pandas as pd

def coeff_pearson(var1, var2):
    var1_avg = sum(var1) / len(var1)
    var2_avg = sum(var2) / len(var2)
    
    num = 0
    den1 = 0
    den2 = 0
    
    for x_i, y_i in zip(var1, var2):
        num += (x_i - var1_avg)*(y_i - var2_avg)
        den1 += (x_i - var1_avg)**2
        den2 += (y_i - var2_avg)**2
    coeff = num / (den1**0.5 * den2**0.5)
    
    return coeff

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes_procesado.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

l_v = ['edad', 'altura', 'peso', 'semestre']

for i, v1 in enumerate(l_v[:-1]):
    var1 = df[v1].tolist()
    for v2 in l_v[i+1:]:
        var2 = df[v2].tolist()
        coeff = coeff_pearson(var1, var2)
        print(f'{v1}, {v2}')
        print(f'\tCoeff: {coeff:.2f}')
        plt.figure()
        plt.scatter(var1, var2)
        plt.title(f'Correlación entre {v1} y {v2}\nr_xy = {coeff:.2f}')
        plt.xlabel(v1)
        plt.ylabel(v2)
        
        
        