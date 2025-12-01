#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 09:29:49 2025

@author: jonathan

@description: Tomando como base los ejercicios
12 y 13, hacer lo siguiente:
    
    - Rehacer el código para calcular las
    estadísticas y graficar los plots para las
    variables numéricas, pero separadas de 
    acuerdo a la variable sexo (h/m).
    - Omitir el cálculo de outliers y bins
"""
import pandas as pd
import matplotlib.pyplot as plt

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes_procesado.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

l_v = ['edad', 'altura', 'peso', 'semestre']

# hombres = (df['sexo'] == 'h')
# mujeres = (df['sexo'] == 'm')

# Boxplots
# df.boxplot(column='edad', by='sexo')
# df.boxplot(column='altura', by='sexo')
# df.boxplot(column='peso', by='sexo')
# df.boxplot(column='semestre', by='sexo')

# # Histogramas
# df['edad'].hist(bins=10, by=df['sexo'])
# df['altura'].hist(bins=10, by=df['sexo'])
# df['peso'].hist(bins=10, by=df['sexo'])
# df['semestre'].hist(bins=10, by=df['sexo'])

for v in l_v:
    df.boxplot(column=v, by='sexo')
    # plt.savefig(args, kwargs)
    df[v].hist(bins=10, by=df['sexo'])
    # plt.savefig(args, kwargs)
    
    
# Estadísticas
df.groupby('sexo').describe()
