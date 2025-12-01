#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 20 09:42:25 2025

@author: jonathan

@description: Calcular distancias
usando la matriz documento-término
"""
import pandas as pd

def euclideanDistance(v1, v2, n=1):
    d = 0 
    # Iterar sobre el conjunto único
    # de llaves de ambos vectores
    s_keys = set(v1.keys()).union(set(v2.keys()))
  
    for key in s_keys:
        d += (v1.get(key, 0) - v2.get(key,0))**2
    
    return d**0.5

def getVocabulary(docs):
    V = set()
    for d in docs:
        V = V.union(set(d))
    return V

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets_processed.csv'

# Leer tweets
df = pd.read_csv(i_f)
tweets = df['texto'].tolist()

# Convertir cada tweet a una 
# lista de palabras
tweets = [tweet.split(' ') 
          for tweet in tweets]

# 1) Obtener vocabulario
V = getVocabulary(tweets)

# 2) Indexar vocabulario
V_s = sorted(list(V))
voc_idx = {w:i for i,w in enumerate(V_s)}

# 3) Generar matriz
# Forma 2: Manejando 
# dispersión con diccionarios
matrix_dt = []
# Iterar sobre cada tweet
for tweet in tweets:
    vector = {}
    # Iterar solo sobre las palabras 
    # del tweet
    for w in tweet:
        idx = voc_idx[w] # Recuperar índice de w
        vector[idx] = vector.get(idx, 0) + 1
    matrix_dt.append(vector)

# Calcular distancias entre vectores
v1 = matrix_dt[0]
v2 = matrix_dt[-1]

d = euclideanDistance(v1, v2, n=len(V))