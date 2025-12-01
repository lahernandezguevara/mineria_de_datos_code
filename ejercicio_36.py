#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 08:25:09 2025

@author: jonathan

@description: Calcular la norma 
euclideana (L2) para un vector.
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

def euclideanNorm(vector):
    norm = sum(v**2 
               for v in vector.values())
    return norm**0.5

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

# Calcular norma L2 de un vector
# l_norm = []
# for vector in matrix_dt:
#     norm = euclideanNorm(vector)
#     l_norm.append(norm)

# Normalizar vectores
matrix_dt_n = []
for vector in matrix_dt:
    norm = euclideanNorm(vector)
    vector_n = {i:f/norm 
                for i,f in vector.items()}
    matrix_dt_n.append(vector_n)