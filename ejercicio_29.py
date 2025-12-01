#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 08:46:58 2025

@author: jonathan

@description: Usando el archivo 
tweets_processed.csv, generar un gráfico de 
barras con las 15 palabras más frecuentes.
"""
import matplotlib.pyplot as plt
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

# Frecuencias de las palabras general
d_freq = freq_words(tweets)

# Ordenar por frecuencia
l_freq = [(f, w) for w, f in d_freq.items()]
l_freq.sort(reverse=True)

# Las 15 palabras más frecuentes
words = [t[1] for t in l_freq[:15]]
freq = [t[0] for t in l_freq[:15]]

# Gráfico de barras
plt.figure()
plt.bar(words, freq)
plt.xticks(rotation=90) # Rotar nombres en eje x
plt.title('Las 15 palabras más frecuentes')
plt.xlabel('Palabra')
plt.ylabel('Frecuencia')

# En cuántos tweets aparecen las palabras más
# frecuentes
d_freq_t = freq_words_tweets(tweets)

# Ordenar por frecuencia
l_freq = [(f, w) 
          for w, f in d_freq_t.items()]
l_freq.sort(reverse=True)

# Las 15 palabras más frecuentes
words = [t[1] for t in l_freq[:15]]
freq = [t[0] for t in l_freq[:15]]

# Gráfico de barras
plt.figure()
plt.bar(words, freq)
plt.xticks(rotation=90) # Rotar nombres en eje x
plt.title('Las 15 palabras más frecuentes')
plt.xlabel('Palabra')
plt.ylabel('#Tweets')