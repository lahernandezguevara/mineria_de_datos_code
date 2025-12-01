#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 08:56:06 2025

@author: jonathan

@description: Hacer una función para preprocesar
y limpiar los documentos/tweets.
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
            if word not in voc: 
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

voc = vocabulary(tweets_p)