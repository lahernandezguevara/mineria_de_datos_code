#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 20 08:58:06 2025

@author: jonathan

@description: Obtener matriz
documento-término para todo el 
conjunto de tweets.
"""
import pandas as pd
import time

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
# Forma 1: Sin tomar en 
# cuenta la dispersión
t = time.time()
matrix_dt = []
# Iterar sobre cada tweet
for tweet in tweets:
    vector = []
    # Contar ocurrencias
    # usando el vocabulario
    for w in V_s:
        f = tweet.count(w)
        vector.append(f)
    matrix_dt.append(vector)
t = time.time() - t
print(f'Forma 1: {t:.2f} s')

# Forma 2: Manejando 
# dispersión con diccionarios
matrix_dt_2 = []
# Iterar sobre cada tweet
t = time.time()
for tweet in tweets:
    vector = {}
    # Iterar solo sobre las palabras 
    # del tweet
    for w in tweet:
        idx = voc_idx[w] # Recuperar índice de w
        vector[idx] = vector.get(idx, 0) + 1
    matrix_dt_2.append(vector)
t = time.time() - t
print(f'Forma 2: {t:.2f} s')

# Construir un tweet usando su vector
vector_tweet = matrix_dt[751] 
l_tweet_1 = []
for idx, f in enumerate(vector_tweet):
    w = V_s[idx]
    l_tweet_1.extend([w]*f)
    
vector_tweet = matrix_dt_2[751] 
l_tweet_2 = []
for idx, f in vector_tweet.items():
    w = V_s[idx]
    l_tweet_2.extend([w]*f)