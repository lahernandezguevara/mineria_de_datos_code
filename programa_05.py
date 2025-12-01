#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 11 08:55:24 2025

@author: jonathan

@description: Diccionarios
"""
### Diccionarios ###
# Colección de datos en forma de 
# pares llave: valor.

# Optimizados para recuperar
# información.

# Las llaves son únicas y deben ser
# no mutables.

# Los valores pueden ser cualquier
# tipo de objeto.

# El acceso a valores es mediante
# las llaves.

# El orden de inserción importa.

d = {0: 'cero', 1: 'uno', 2: 'dos',
     3: 'tres'}

# Acceso mediante llaves
print(d[0])
# print(d['s']) # Error

# Si no existe, regresa None
# por default
print(d.get(1))
# Regresar otra cosa
print(d.get('s', 'No existe'))

# Cambiar los valores de llaves
d[1] = 'one'

# Agregar un par 
d[(1,1)] = 'tupla'
# d[[1]] = 'hola'

# Agregar más de un par
d.update({6: 'seis', 
          7:'siete', 
          'ocho': 8})

# Eliminar una llave
del d['ocho']

# Limpiar el diccionario
d.clear()

# Formas para iterar sobre un 
# diccionario
# Por llaves
for key in d.keys():
    print(key)

# Por valores
for value in d.values():
    print(value)
    
# Por items (pares)
# tupla
for t in d.items():
    print(t)

# Desempaquetar la tupla
for key, value in d.items():
    print(key, value)

# Ejercicio.
lista = [1,1,1,2,9,9,-1,3,
         5,6,7,7,7,7] 

d_freq = {}
for i, val in enumerate(lista):
    d_freq[val] = d_freq.get(val, 0) + 1
    print(f'Iteración {i}: {d_freq}')

l_freq = [(v,k) for k, v in d_freq.items()]
l_freq.sort(reverse=True)

for v, k in l_freq:
    print(f'{k} aparece {v} veces')