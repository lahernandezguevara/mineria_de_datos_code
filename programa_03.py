#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 09:32:29 2025

@author: jonathan

@description: Comprensión de listas
"""

# Sintaxis
lista = [val**2 for val in range(100)]

lista_2 = []
for val in range(100):
    if val%2 == 0: 
        lista_2.append(val**2)

lista_3 = [val**2 for val in range(100)
         if val%2 == 0]

lista_4 = ["par" if val%2==0 else "impar"
           for val in range(100)]

# Toda comprensión de listas se puede
# llevar a ciclos for
# No todo ciclo for se puede llevar
# a comprensión de listas

