#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 11 08:08:01 2025

@author: jonathan

@description: Tuplas y conjuntos
"""
### Tuplas ###
# Colección ordenada de objetos
# Se puede acceder a sus elementos
# mediante índices.
# No es mutable.

tupla = ()
tupla = ('tuplas', 'son', 'como',
         'listas', 1, 2, [3, 5.8])

# Acceder mediante índices
# Rango de 0 a len(tupla)-1

print(tupla[0])
print(tupla[-1])

# No mutables
# tupla[0] = 'hola' # Error

# Concatenación
t2 = tupla + (1,2,3)

# Agregar un único elemento
t3 = tupla + (1,)

# Slicing 
t4 = t3[:4] + t3[5:]

# Si la eliminación o inserción
# de elementos es frecuente, pues
# no es recomendable usar una tupla.

# Casting
lista = list(t4)
tupla = tuple(lista)

# Funciones 
# index(val)
print(t4.index('tuplas'))

# Repetición
t5 = t4 * 5

# Count
print(t4.count('tuplas'))

# Desempaquetamiento de tuplas
t = ('a', 'b', 'c')

# Debe haber una equivalencia
v1, v2, v3 = t

for elemento in tupla:
    print(elemento)
    
# Notas:
# El acceso es más rápido que en 
# listas.
# Son útiles cuando la colección
# de objetos nunca va a cambiar.
# Nunca comenzar con una tupla vacía
# mejor comenzar con una lista y
# después hacer el casting.

### Conjuntos ###
# Colección de elementos que no
# están ordenados y no se repiten.
# Son mutables
# No hay orden -> no están indexados.

a = set()
a = {1, 2, 3, 4, 4, 'a', 'b'}

# No están indexados
# print(a[0]) # Error

b = {'a', 'b', 'c', 7, 9}

# Operaciones con conjuntos
# Intersección -> Elementos que
# aparecen en ambos conjuntos
c = a.intersection(b)
print(c)

# Unión -> Junta los dos conjuntos
d = a.union(b)
print(d)

# Diferencia -> Todo lo que hay en
# A, pero no en B
e = a.difference(b)
print(e)

f = b.difference(a)
print(f)

# Otros métodos.
# Agregar elementos
a.add('hola')
c.update(['hola', 'mundo', 'Python'])

# Eliminar elementos
# b.remove('a')

# Elimina un elemento, pero regresa
# cual fue. Elimina al azar.
elemento = b.pop()

for elemento in b:
    print(elemento)

# Casting
lista = list(b)
tupla = tuple(b)
# string = str(b)

# Notas:
# En cuestión de búsqueda y acceso,
# son más rápidos que listas o
# tuplas.
# Son útiles cuando tenemos 
# elementos que no se repiten.

texto = 'elementos que no se repiten elementos que no se repiten'
voc = set(texto.split(' '))
