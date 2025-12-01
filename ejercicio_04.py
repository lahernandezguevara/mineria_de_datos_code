#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  1 08:15:45 2025

@author: jonathan

@description: Tomando como base el 
ejercicio anterior, transformar
la variable numérica de peso a una
variable ordinal.

Para la variable de peso calcular
las frecuencias y porcentajes en
los rangos [0-50], [50-60], [60-70],
[70-80] y [80+].

"""
import matplotlib.pyplot as plt
import pandas as pd

def resumen(df, var, w_d):
    # Recuperar los valores de la
    # variable var
    freq = df[var].tolist()

    # Convertir datos a minúsculas
    # freq = [val.lower().strip() 
    #         for val in freq]

    # Frecuencias por diccionarios
    
    d_f = {}
    for v in freq:
        if type(v) == str:
            tokens = v.lower().strip().split('/')
        else:
            tokens = [v]
        
        # Si es variable nominal/ordinal
        if var != 'peso':
            for token in tokens:
                if token != '':
                    d_f[token] = d_f.get(token, 0) + 1
        else: # Es la variable peso
            if v <= 50:
                d_f['[0-50]'] = d_f.get('[0-50]', 0) + 1
            elif v <= 60:
                d_f['[50-60]'] = d_f.get('[50-60]', 0) + 1
            elif v <= 70:
                d_f['[60-70]'] = d_f.get('[60-70]', 0) + 1
            elif v <= 80:
                d_f['[70-80]'] = d_f.get('[70-80]', 0) + 1
            else:
                d_f['[80+]'] = d_f.get('[80+]', 0) + 1
    # Porcentajes
    l_p = []
    for k, v in d_f.items():
        l_p.append((v/sum(d_f.values()), 
                    v, k))

    # Ordenar porcentajes
    l_p.sort(reverse=True)
    l_f = []
    l_c = []
    for p, f, c in l_p:
        print(f'{c} -> {p:.2f} -> {f}')
        # Recuperar la categoría y la
        # frecuencia
        l_f.append(f)
        l_c.append(c)

    # Gráfico de pastel
    plt.figure()
    plt.pie(l_f, labels=l_c)
    plt.title(f'Variable {var}')
    plt.savefig(w_d+f'{var}_pie.pdf')

    # Gráfico de barras
    plt.figure()
    plt.bar(l_c, l_f)
    plt.title(f'Variable {var}')
    plt.xlabel('Categorías')
    plt.ylabel('Frecuencia')
    plt.savefig(w_d+f'{var}_bar.pdf')

    return

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# l_v = ['sexo', 'uso_ia', 'sustituir_ia',
#        'semestre']
l_v = ['peso']

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')