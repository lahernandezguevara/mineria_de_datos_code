#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 08:31:04 2025

@author: jonathan

@description: Tomando como base el ejercicio previo,
convertir los caracteres acentuados (vocales) por
no acentuados.

'días' -> 'dias'
"""
from nltk.corpus import stopwords
import pandas as pd
import re

def replace_accents(word):
    # Sustituir caracteres con acento 
    # por 
    word = word.replace('á', 'a')
    word = word.replace('é', 'e')
    word = word.replace('í', 'i')
    word = word.replace('ó', 'o')
    word = word.replace('ú', 'u')
    return word

def vocabulary(docs):
    # Vocabulario en un conjunto de
    # documentos
    voc = set()
    for doc in docs:
        for word in doc:
            # Si la palabra no está en voc
            # se agrega
            if word not in voc: 
                voc.add(word)
    return voc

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

voc_p = vocabulary(tweets_p)
print(f'Tamaño del vocabulario: {len(voc_p)}')

# Remover vocales con acento por sus versiones
# sin acento
tweets_p2 = []
for tweet in tweets_p:
    tweet_na = [replace_accents(word) for word in tweet]
    tweets_p2.append(tweet_na)

# tweets_p2 = [[replace_accents(word) for word in tweet]
#              for tweet in tweets_p]

voc_n = vocabulary(tweets_p2)
print(f'Tamaño del vocabulario: {len(voc_n)}')