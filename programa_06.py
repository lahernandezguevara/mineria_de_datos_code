#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:16:08 2025

@author: jonathan
@description: Funciones integradas.
"""
# Función type
# Devuelve el tipo de dato 
print(type(6))
print(type('s'))
print(type([1, 2]))

# Funciones para números.
print(max([1,2,3,4]))
print(min([1,2,3,4]))
print(sum([1,2,3,4]))

print(abs(-1.34))

# Funciones de ordenamiento.
# Sorted()
# Regresa una nueva colección
# de objetos ordenada
lista_o = sorted([0, -1, -2, 4, 5.3])
print(lista_o)

# Enumerar elementos de
# una colección.
# enumerate(c)
for t in enumerate(lista_o):
    print(t)
    
for i, e in enumerate(lista_o):
    print(f'Índice {i}, elemento {e}')
    
# Empaquetar elementos de más
# de una colección
# zip(c1, c2, c3, c_n)
lista_1 = [1, 2, 3, 4]
lista_2 = ['a', 'b', 'c', 'd']

for t in zip(lista_1, lista_2):
    print(t)

lista_1.extend([5, 6])
# zip se detiene de acuerdo a la
# colección con menor número de
# elementos
for t in zip(lista_1, lista_2):
    print(t)

