#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:57:21 2025

@author: jonathan

@description: Generar números aleatorios,
              y manejo de archivos
              generales
"""
## Números aleatorios
import random as rn

# Establecer una semilla
# permite reproducibilidad
# del código.
rn.seed()
# print(rn.random())

## Archivos
# Directorio
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
# Archivo 
o_f = w_d + 'sample.txt'

# Modos con open
# r -> read o lectura
# w -> write o escritura/sobreescribir
# a -> append o escritura al final
# del archivo

# a+
# w+

# Crear un archivo
with open(o_f, 'w', encoding='utf-8') as file:
    for i in range(10):
        file.write(str(i)+'\n')
        # file.write(f'{i}\n')
        
# Añadir información a un archivo
with open(o_f, 'a', encoding='utf-8') as file:
    for i in range(10):
        file.write(str(i*i)+'\n')

# Leer información a un archivo
with open(o_f, 'r', encoding='utf-8') as file:
    for line in file:
        # print(line)
        # temp = line.strip()
        temp = line.replace('\n', '')
        print(temp)

# Ejercicio.
# Obtener las frecuencias de los
# números dentro de la lista.

lista = [rn.randint(0, 11) 
         for i in range(100)]

d_freq = {}
for ele in lista:
    d_freq[ele] = d_freq.get(ele, 0) + 1

l_freq = [(v, k) for k, v in d_freq.items()]
l_freq.sort(reverse=True)
# Generar un archivo txt de salida
# donde cada línea siga la forma
# número:frequencia

with open(w_d+'ejercicio_01.txt', 'w', encoding='utf-8') as file:
    # Escribir el contenido
    for i, k in l_freq:
        file.write(f'{k}:{i}\n')
    
# Salida esperada.
# 0:12
# -1:11
# 1:8
# 9:1