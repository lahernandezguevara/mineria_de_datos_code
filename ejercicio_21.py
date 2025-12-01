#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 09:43:32 2025

@author: jonathan

@description: Implementar una función para
calcular la correlación punto-biseral.
"""

def coeff_bis(cont_var, cat_var, group_1):
    coeff = 0
    n = len(cont_var)

    # Número de elementos por grupo
    n1 = cat_var.count(group_1)
    n0 = n - n1
    
    # Medias en cada grupo
    m1 = sum(x for x, y in zip(cont_var, cat_var) 
             if y == group_1)/n1
    m0 = sum(x for x, y in zip(cont_var, cat_var) 
             if y != group_1)/n0
    
    # Media general
    m = sum(cont_var)/n
    # Varianza
    var = sum((val-m)**2 for val in cont_var) / (n-1)
    # Desviación estándar
    std = var**0.5
    
    coeff = ((m1-m0)/std) * ((n1*n0)/n**2)**0.5
    return coeff

calif = [6, 6, 6, 7, 10, 10]
sexo = ['h', 'h', 'h', 'h', 'm', 'm']
coeff_ = coeff_bis(calif, sexo, 'h')
print(coeff_)