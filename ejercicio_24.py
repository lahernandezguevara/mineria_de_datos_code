#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 27 09:43:39 2025

@author: jonathan

@description: Usando como base el ejercicio previo,
incluir la eliminación de palabras vacías (stopwords)
mediante la librería NLTK.
"""
from nltk.corpus import stopwords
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

def remove_stopwords(words, s_sw):
    words_p = [word for word in words 
               if word not in s_sw]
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

# Eliminando palabras muy cortas o muy largas
tweets_p = [remove_short_long_words(tweet)
             for tweet in tweets_p]

# Eliminar palabras vacías (stopwords)
s_sw = set(stopwords.words('spanish'))

tweets_p = [remove_stopwords(tweet, s_sw)
             for tweet in tweets_p]

# Promedio de palabras después de eliminar
# palabras vacías
avg_w = sum(len(tweet) for tweet in tweets_p) / len(tweets_p)
print(f'Avg. words per tweet: {avg_w:.2f}')

# Encontrar el vocabulario de los tweets
# tweet_1 = ['hola', 'mundo', 'hola']
# tweet_2 = ['ejercicio', 'hola']
# tweet_3 = ['minería', 'datos']

# vocabulario = set('hola', 'mundo', 'ejercicio', 'minería', 'datos')
voc = set()
for tweet in tweets_p:
    for word in tweet:
        # Si la palabra no está en voc
        # se agrega
        if word not in voc: 
            voc.add(word)

print(f'Tamaño del vocabulario: {len(voc)}')
