#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 08:21:02 2025

@author: jonathan

@description: Tomando como base el ejercicio
previo, generar un archivo CSV con 
el conjunto de datos procesado.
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

# Categorías
user = df['usuario'].tolist()
sex = df['sexo'].tolist()

# Conjunto de palabras vacías
s_w = set(stopwords.words('spanish'))

# Preprocesar los tweets
tweets_p = [preproc_doc(tweet, s_w) 
            for tweet in tweets]

# Tratar con etiquetas de la variable
# sexo
for i, s in enumerate(sex):
    if s == 'hombre1' or s == 'hombre2':
        sex[i] = 'hombre'
    if s == 'mujer1' or s == 'mujer2':
        sex[i] = 'mujer'

# t_idx = [sex[i] for i, t in enumerate(tweets_p) 
#          if len(t)==0]

# Conservar los documentos que
# tengan una palabra o más
user_f = []
sex_f = []
tweets_f = []
for u, s, t in zip(user, sex, tweets_p):
    if len(t) > 0: # Contiene una o más palabras
        user_f.append(u)
        sex_f.append(s)
        
        # t es una lista de strings
        # hay que convertirlo a un
        # único string
        tweets_f.append(' '.join(t))

# Crear dataFrame final
df_f = pd.DataFrame({'usuario': user_f, 
                     'sexo': sex_f,
                     'texto': tweets_f})
df_f.to_csv(w_d+'tweets_processed.csv', 
            index=None)