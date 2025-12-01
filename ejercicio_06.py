#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep  1 09:06:00 2025

@author: jonathan

@description: Tomando como base el
ejercicio anterior, hacer una función
que calcule el resumen de los cinco
números: mínimo, Q1, mediana (Q2),
Q3, máximo.

El resumen de los cinco números se
calcula en una función separada.

Incluir el diagrama de caja para
cada variable

"""
import matplotlib.pyplot as plt
import pandas as pd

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

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')
    
# Resumen de las variables de
# intervalo/razón

## Edad ##
# Entre 19 años y 22 años se 
# concentra el 50% de los datos.
# Los whiskers son 16 años y 25 años.
# La mediana es 20 años, indicando
# que si se toma una muestra aleatoria
# su edad tiene una alta probabilidad
# de estar cerca de esta.
# Un 25% de los estudiantes tienen
# entre 16 y 19 años.

## Altura ##
# Entre 1.62 m y 1.75 m se 
# concentra el 50% de los datos.
# La mediana es 1.69 m, indicando
# que si se toma una muestra aleatoria
# su altura tiene una alta probabilidad
# de estar cerca de esta.
# Un 75% de los estudiantes tienen
# una altura entre 1.47 m y 1.75 m.

## Peso ##
# Entre 58 kg y 75 kg se 
# concentra el 50% de los datos.
# La mediana es 65 kg, indicando
# que si se toma una muestra aleatoria
# su peso tiene una alta probabilidad
# de estar cerca de esta.
# Un 25% de los estudiantes tienen
# un peso entre 42 kg a 58 kg.

## Semestre ##
# Un 50% de los estudiantes están
# cursando entre el tercer y octavo
# semestre.
# La mediana es el cuarto semestre,
# indicando que si se toma una muestra 
# aleatoria el semestre tiene una 
# alta probabilidad de estar cerca 
# de esta.
# Un 25% de los estudiantes cursan
# entre el cuarto y octavo semestre.
