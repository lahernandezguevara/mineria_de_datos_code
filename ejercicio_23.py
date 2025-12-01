#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 27 09:12:16 2025

@author: jonathan

@description: Tomando como base el ejercicio
previo:
    
Eliminar secuencias de caracteres
alfabéticos de menos de 3 caracteres y más de
20 caracteres.
"""
import pandas as pd
import re

# def replace_accents(texto):
#     # Sustituir caracteres con acento 
#     # por 
#     texto_p = texto.replace('á', 'a').replace('é', 'e')
#     texto_p = texto_p.replace('í', 'i').replace('ó', 'o')
#     texto_p = texto_p.replace('ú', 'u')
#     return texto_p

# Eliminando palabras de longitud corta o
# muy grande
def remove_short_long_words(words):
    words_p = [word for word in words 
               if len(word)>2 and len(word) < 21]
    return words_p

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets.csv'

# Leer tweets
df = pd.read_csv(i_f)

# Convertir los tweets a lista
tweets = df['publicacion'].tolist()

# Transformar cada tweet en minúsculas.
tweets_p = [tweet.lower() for tweet in tweets]

# Separar cada publicación en tokens
# usando una expresión regular y
# considerando caracteres con acento
tweets_p = [re.findall(r'[a-záéíóúñ]+', tweet) for tweet in tweets_p]

# Promedio de palabras por tweet, previo
# a eliminar palabras de longitudes cortas
# o grandes
avg_prev = sum(len(tweet) for tweet in tweets_p) / len(tweets_p)
print('Previo a remover palabras no relevantes')
print(f'Promedio de palabras: {avg_prev:.2f}')

tweets_p = [remove_short_long_words(tweet)
             for tweet in tweets_p]
avg_post = sum(len(tweet) for tweet in tweets_p) / len(tweets_p)
print('\nDespués de remover palabras no relevantes')
print(f'Promedio de palabras: {avg_post:.2f}\n')

# Verificar si hay tweets vacíos después
# de eliminar algunas secuencias de caracteres
for i, tweet in enumerate(tweets_p):
    if len(tweet) == 0:
        print(f'Tweet #{i} no contiene info.')