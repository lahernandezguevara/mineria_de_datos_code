#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 09:01:00 2025

@author: jonathan

@description: Generar matriz mediante
el método TF-IDF
"""
import pandas as pd

def cosineDistance(v1, v2):
    # Conjunto de llaves de ambos
    # vectores
    s_keys = set(v1.keys()).intersection(set(v2.keys()))
    
    cosine_similarity = 0
    for key in s_keys:
        cosine_similarity += v1[key]*v2[key]
    
    return 1 - cosine_similarity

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
    
# Calcular idf(t)
# idf(t) = log(n/df(t))
# donde t es una palabra en V
# df(t) = #Docs que contienen a t
n = len(matrix_dt) 

# 1) Calcular df(t)
df_t = {}
for t in V:
    idx_t = voc_idx[t] # Índice de t
    df_t[idx_t] = 0
    for vector in matrix_dt:
        if idx_t in vector:
            df_t[idx_t] +=1

# 2) Calcular idf(t) 
import math as mt
idf = {}
for t in V:
    idx_t = voc_idx[t] # Índice de t
    idf[idx_t] = mt.log(n/df_t[idx_t])

# 3) Generar matriz tf-idf
matrix_tfidf = []
for vector in matrix_dt:
    vector_nuevo = {i:f*idf[i] 
                    for i, f in vector.items()}
    matrix_tfidf.append(vector_nuevo)
    
# 4) Normalizar los vectores de tfidf
matrix_normalized = []
for vector in matrix_tfidf:
    norm = euclideanNorm(vector)
    vector_n = {i:f/norm 
                for i,f in vector.items()}
    matrix_normalized.append(vector_n)

# Distancia coseno
v1 = matrix_normalized[1]
v2 = matrix_normalized[2]

d_cosine = cosineDistance(v1, v2)
print(f'Distancia coseno = {d_cosine:.2f}')