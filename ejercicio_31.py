#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 09:23:55 2025

@author: jonathan

@description: Generar una nube de palabras
para cada valor posible en la columna sexo.

Además, encontrar las palabras que tienen 
en común.
"""
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd

# Frecuencias generales
def freq_words(docs):
    d_freq = {}
    for doc in docs:
        for word in doc:
            # Si la palabra está en
            # el diccionario
            if word in d_freq:
                d_freq[word] += 1
            # Si no está la palabra
            else: 
                d_freq[word] = 1
            
            # d_freq[word] = d_freq.get(word, 0) + 1
    return d_freq

# En cuántos tweets aparecen
def freq_words_tweets(docs):
    d_freq = {}
    for doc in docs:
        for word in set(doc):
            # Si la palabra está en
            # el diccionario
            if word in d_freq:
                d_freq[word] += 1
            # Si no está la palabra
            else: 
                d_freq[word] = 1
            
            # d_freq[word] = d_freq.get(word, 0) + 1
    return d_freq

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets_processed.csv'

# Leer tweets
df = pd.read_csv(i_f)

# Convertir los tweets a lista
tweets = df['texto'].tolist()

# Convertir cada tweet en una lista
# de strings
tweets = [tweet.split(' ') for tweet in tweets]

# Columna sexo
sexo = df['sexo'].tolist()

# Separando tweets por sexo
tweets_h = []
tweets_m = []
for s, t in zip(sexo, tweets):
    if s == 'hombre':
        tweets_h.append(t)
    else:
        tweets_m.append(t)

# Generar nubes de palabras
# Mujeres
d_freq = freq_words(tweets_m)
voc_m = set(d_freq.keys())

wordcloud = WordCloud(max_words=50,
                      background_color='white',
                      width=1024, height=1024)
wordcloud.generate_from_frequencies(d_freq)

# Mostrar la imagen generada
plt.figure()
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.title("Mujeres")
plt.savefig(w_d+'wordcloud_mujeres.pdf')

# Hombres
d_freq = freq_words(tweets_h)
voc_h = set(d_freq.keys())

# Generar nube de palabras
wordcloud = WordCloud(max_words=50,
                      background_color='white',
                      width=1024, height=1024)
wordcloud.generate_from_frequencies(d_freq)

# Mostrar la imagen generada
plt.figure()
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.title("Hombres")
plt.savefig(w_d+'wordcloud_hombres.pdf')

# Palabras que se usan en ambos sexos
v_comun = voc_m.intersection(voc_h)

# Palabras que usan hombres pero no
# las mujeres
words_h = voc_h.difference(voc_m)

# Palabras que usan mujeres pero no
# los hombres
words_m = voc_m.difference(voc_h)