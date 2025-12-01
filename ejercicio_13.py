#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 08:27:09 2025

@author: jonathan

@description: Procesar el conjunto de datos
info_estudiantes.csv directamente con Pandas.
"""
import pandas as pd
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Verificar si existen valores NaN o null
print(df.isnull().sum())

# Variable sexo
df['sexo'].unique() # Posibles valores en sexo
df['sexo'] = df['sexo'].str.lower()
df['sexo'] = df['sexo'].str.strip()

# Variable sustituir_ia
df['sustituir_ia'].unique() # Posibles valores en sexo
df['sustituir_ia'] = df['sustituir_ia'].str.lower()
df['sustituir_ia'] = df['sustituir_ia'].str.strip()

# Variable uso_ia
df['uso_ia'].unique()
df['uso_ia'] = df['uso_ia'].str.lower()
df['uso_ia'] = df['uso_ia'].str.strip()

uso_ia = df['uso_ia'].tolist()
unique = ('chatgpt', 'copilot', 'gemini',
          'otro', 'n')

uso_ia_processed = []
for val in uso_ia:
    # Verificar que no termine con /
    if val[-1] == '/':
        val = val[:-1]
    temp = set(val.split('/'))
    
    comb = set([i if i in unique else 'otro'
            for i in temp])
    uso_ia_processed.append('/'.join(comb))
    
    # comb = []
    # for i in temp:
    #     if i in unique and i not in comb:
    #         comb.append(i)
    #     elif 'otro' in comb:
    #         continue
    #     else:
    #         comb.append('otro')

o_f = 'info_estudiantes_procesado.csv'
df['uso_ia'] = uso_ia_processed 
df.to_csv(w_d+o_f, index=False)