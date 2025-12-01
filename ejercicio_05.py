#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  1 08:47:08 2025

@author: jonathan

@description: Para cada variable de
intervalo/razón: edad, altura, peso
y la variable semestre.

Hacer una función que reciba el
DataFrame y el nombre de la variable
a analizar. 

Obtener un gráfico de dispersión
natural y uno ordenado.
"""
import matplotlib.pyplot as plt
import pandas as pd

def resumen(df, var, w_d):
    values = df[var].tolist()
    
    # Gráficos
    # Dispersión natural
    plt.figure()
    plt.scatter(range(len(values)),
                values)
    plt.ylabel(var)
    plt.title(f'Variable {var} no ordenada')
    plt.savefig(w_d+f'{var}_scatter_natural.pdf')
    
    # Dispersión ordenada
    # ordenar values en forma
    # ascendente
    s_values = sorted(values)
    plt.figure()
    plt.scatter(range(len(values)),
                s_values)
    plt.ylabel(var)
    plt.title(f'Variable {var} ordenada')
    plt.savefig(w_d+f'{var}_scatter_sorted.pdf')

    return

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Lista de variables
l_v = ['edad', 'altura', 'peso',
       'semestre']

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')