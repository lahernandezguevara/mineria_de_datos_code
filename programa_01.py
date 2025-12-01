#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 08:10:57 2025

@author: jonathan

@description: Listas
"""
# ¿Qué es una lista?
# Colecciones ordenadas de objetos
# que son mutables.

# Están indexados, es decir, se
# puede acceder a sus elementos
# mediante índices.

# Los elementos pueden ser de 
# diferentes tipos.

# Objeto iterable

lista = [1, 2, 3, 4, 5, 6]
lista_2 = [1, 'a', 'b', [1,2], ('s', 'a'), 6]

# Índices
print(lista[-1])

# Slicing
# Regresa una lista
print(lista_2[:3])
print(lista_2[::6])
print(lista_2[-3:])
print(lista_2[::-1])

# Funciones
# Tamaño de la lista
size = len(lista)

# Agregar un elemento
lista.append('h')

# Extender lista
lista.extend(lista_2)
print(lista)

# Eliminar elementos
lista.pop(0)

# Insertar elemento 
# en una determinada
# posición
lista_2.insert(4, [3,4])

# Eliminar primer ocurrencia
lista.remove(6)

# Buscar en la lista
lista_2.index('b')

# Concatenación
lista_3 = lista + lista_2

# Repetición de lista
lista_4 = [1,2,3]
lista_5 = lista_4 * 3

# Operadores de membresía
val = 'hola'
print(val not in lista_5)

# Contar apariciones
# count() regresa 0 si no está
# si está, regresa el número de
# ocurrencias
lista_5.append(1)
print(lista_5.count('s'))

# Ordenamiento
lista_6 = [(2,4), (1,2), 
           (1,1), (6,5)]
lista_6.sort()

# Limpiar 
lista.clear()

# Problemas con referencias
lista = [[1],[2],[3],[4]]
lista_1 = lista.copy()

lista_1[0][0] = 'a'
print(lista)
print(lista_1)

for l_i in lista:
    for ele in l_i:
        print(ele)
