#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 09:05:41 2025

@author: jonathan

@description: Cadenas de caracteres
"""
s = "hola mundo"
print(s[:3])
print(s[::-1])

# No son mutables
# s[0] = 's'
s_2 = 'python'

s_3 = s + ' -> ' +s_2
print(s_3 * 2)

# tamaño
print(len(s_3))

# Los strings no son mutables
# cada operación regresa un nuevo
# string
print(s_3)

# Separar string en substrings
# mediante un caracter
print(s_3.split(' '))
print(s_3.split('o'))

# Unir una secuencia de strings
l_strings = ['h', 'o', 'l', 'a']
print("-".join(l_strings))

l_int = [1,2,3,4,5]
print("-".join(str(ele) for ele in l_int))

# Convertir en mayúsculas o
# minúsculas
print(s_3.upper())
print(s_3.lower())

# strip()
# Eliminar whitespaces
# o caracteres vacíos
print(" hola\t\n\r   ".strip())

# Remplazar un caracter
print("holaaaaa".replace("a", "A", 1))

# Comprobar caracteres
print("hola1".isalpha())
print("123".isdigit())
print("j1239".isalnum())
# print("1230 12".isdecimal())
print("\n".isspace())

# Encontrar una secuencia de 
# caracteres dentro de otro
print("hola mundo".find('mu'))
