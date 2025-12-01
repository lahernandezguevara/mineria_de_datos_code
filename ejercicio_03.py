#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 08:56:32 2025

@author: jonathan

@description: Para las variables 
              nominales sexo, uso_ia,
              sustituir_ia y la variable
              ordinal semestre, calcular
              las frecuencias y 
              porcentajes de cada valor.
              
              Para la variable uso_ia
              separar las combinaciones
              (chatgpt/gemini) a 
              chatgpt, gemini.
              
              Imprimir los valores en
              forma descendente por 
              porcentajes.
              
              Hacer un gráfico de
              barras y uno de pastel.
              
              Implementar un función
              que haga todo lo anterior
              dado el nombre de la
              variable.
               
"""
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
        
        for token in tokens:
            if token != '':
                d_f[token] = d_f.get(token, 0) + 1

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

import matplotlib.pyplot as plt
import pandas as pd

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

l_v = ['sexo', 'uso_ia', 'sustituir_ia',
       'semestre']

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')

# Los valores deepseek y claude en 
# la columna uso_ia se pueden considerar
# como malos. En la recolección solo
# se contaba con las opciones de 
# ChatGPT, Gemini, Copilot, otro o n.
 