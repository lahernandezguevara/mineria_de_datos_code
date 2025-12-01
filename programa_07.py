#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:29:27 2025

@author: jonathan

@description: Funciones definidas
              por el usuario.
"""

# Sintaxis
# def nombre_funcion(parámetros):
#    return ()

# Imprimir algo 
def funcion_1():
    print('Hola Mundo')
    return 

# Saludo personalizado
def funcion_2(nombre):
    print(f'Hola {nombre}')
    return 

def funcion_3(nombre='persona'):
    """
    
    Parameters
    ----------
    nombre : TYPE, optional
        DESCRIPTION. The default is 'persona'.

    Returns
    -------
    None.

    """
    print(f'Hola {nombre}')
    return 

# Cuadrado de un número
def cuadrado(n=0):
    return n*n

# Operaciones sobre un número
def operaciones(n=0):
    return n*n, n**(0.5), n**3

def suma(lista = []):
    return sum(lista)

funcion_1()
funcion_2('Minería de datos')
funcion_3()

s = cuadrado(3.1416)
print(f'{s:03}')

# Regresando más de un elemento
tupla = operaciones(2)
v1, v2, v3 = operaciones(3)
v1, v2, _ = operaciones(4)

print(operaciones(4)[:2])

### Atrapando errores ###
l = [1, 2, 3.0, 'a']
print(suma(l))

try:
    suma(l)
except:
    print("Error al realizar la suma")

print('El programa sigue')