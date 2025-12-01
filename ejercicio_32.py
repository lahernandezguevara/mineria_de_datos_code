#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 08:19:01 2025

@author: jonathan

@description: Calcular el índice 
Jaccard entre cada par de usuarios.

Después, encontrar los dos usuarios
más similares para cada usuario.
"""
def Jaccard(A, B):
    j = len(A.intersection(B)) / len(A.union(B))
    return j

def getWordSet(l_tweets):
    all_tweets = ' '.join(l_tweets)
    return set(all_tweets.split(' '))

import pandas as pd
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets_processed.csv'

# Leer tweets
df = pd.read_csv(i_f)

# Convertir los tweets a lista
# tweets = df['texto'].tolist()

# Usuarios
users = df['usuario'].unique()

# Generar combinaciones
d_jaccard = {}
wordsets = {}
for i, u1 in enumerate(users[:-1]):
    # Tweets de usuario 1
    tweets_u1 = df[df['usuario'] == u1]['texto'].tolist()
    wordset_u1 = getWordSet(tweets_u1)
    wordsets[u1] = wordset_u1
    
    for u2 in users[i+1:]:
        # Calcular el índice
        # Jaccard
        # Tweets de usuario 2
        tweets_u2 = df[df['usuario'] == u2]['texto'].tolist()
        wordset_u2 = getWordSet(tweets_u2)
        wordsets[u2] = wordset_u2
        
        # Jaccard
        i_j = Jaccard(wordset_u1, wordset_u2)
        
        # Guardar resultado
        d_jaccard[(u1, u2)] = i_j

# Obtener los usuarios más similares
# para cada usuario.
k = 2 # Número de usuarios más similares
for u1 in users[:5]:
    sim = []
    for key, value in d_jaccard.items():
        if u1 in key:
            sim.append((value, key))

    most_similar = sorted(sim, reverse=True)
    print(f'{u1}')
    for i in most_similar[:k]:
        print(f'\t{i[1]} {i[0]:.4f}')

# Dada un lista de términos, encontrar 
# el usuario más similar
l_terms = ['hola', 'mundo', 'hola']
s_terms = set(l_terms)
results = []
for user, wordset in wordsets.items():
    i_j = Jaccard(s_terms, wordset)
    results.append((i_j, user))

print(f'\n\nPara: {s_terms}')    
most_similar = sorted(results, reverse=True)
for i in most_similar[:5]:
    print(f'\t{i[1]} {i[0]:.4f}')