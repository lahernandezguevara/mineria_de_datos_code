#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 09:32:15 2025

@author: jonathan

@description: Tomando como base el ejercicio previo, 
hacer una función que reciba los tweets preprocesados
y devuelva un diccionario con la frecuencia de cada 
palabra.

También, obtener una lista de las palabras ordenadas
por frecuencia.
"""
from nltk.corpus import stopwords
import pandas as pd
import re

def vocabulary(docs):
    # Vocabulario en un conjunto de
    # documentos
    voc = set()
    for doc in docs:
        for word in doc:
            # Si la palabra no está en voc
            # se agrega
            # if word not in voc: 
            voc.add(word)
    return voc

# Sustituir caracteres con acento 
# por sus versiones sin acento
def replace_accents(word):    
    word = word.replace('á', 'a')
    word = word.replace('é', 'e')
    word = word.replace('í', 'i')
    word = word.replace('ó', 'o')
    word = word.replace('ú', 'u')
    return word

# Eliminando palabras de longitud corta o
# muy grande
def remove_short_long_words(words):
    words_p = [word for word in words 
               if len(word)>2 and len(word) < 21]
    return words_p

# Eliminar palabras vacías
def remove_stopwords(words, s_sw):
    words_p = [word for word in words 
               if word not in s_sw]
    return words_p

# Preprocesar un documento/tweet
def preproc_doc(doc, s_w):
    # doc = 'hola mundo,'
    
    # 1. Obtener tokens (palabras) del
    # documento en minúsculas
    doc = re.findall(r'[a-záéíóúñ]+', doc.lower())
    
    # 2. Eliminar palabras muy cortas o
    # muy largas
    doc = remove_short_long_words(doc)
    
    # 3. Remover palabras vacías
    doc = remove_stopwords(doc, s_w)
    
    # 4. Remover caracteres con acento por
    # versiones sin acento
    doc = [replace_accents(word) for word in doc]
    
    return doc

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

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets.csv'

# Leer tweets
df = pd.read_csv(i_f)

# Convertir los tweets a lista
tweets = df['publicacion'].tolist()

# Conjunto de palabras vacías
s_w = set(stopwords.words('spanish'))

# Preprocesar los tweets
tweets_p = [preproc_doc(tweet, s_w) 
            for tweet in tweets]

# Vocabulario
# voc = vocabulary(tweets_p)

# Frecuencia de palabras
d_words = freq_words(tweets_p)
voc = set(d_words.keys())

# Ordenar palabras por frecuencia
l_words = [(freq, word) for word, freq in d_words.items()]
l_words.sort()

# Palabra más frecuente
word = l_words[-1][1]
freq = l_words[-1][0]
print(f'Palabra más frecuente es {word} con {freq}')

# ¿En cuántos tweets aparece la palabra más frecuente?
counter = 0
for tweet in tweets_p:
    if word in tweet:
        counter += 1

print(f'{word} aparece en {counter} tweets')

# ¿En cuántos tweets aparecen las 5 palabras 
# más frecuentes?

