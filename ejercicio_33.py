#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 08:48:53 2025

@author: jonathan

@description: Calcular las 
probabilidades condicionales para
cada una de las palabras en cada 
categoría de la variable sexo.

Usar las definiciones de Multinomial
y Bernoulli.
"""
import pandas as pd

def getFreqMultinomial(docs):
    # Diccionario tipo
    # palabra: frecuencia
    d_freq = {}
    
    # Iterar sobre cada 
    # documento
    for d_i in docs:
        # Dividir el documento
        # en tokens/palabras
        l_tokens = d_i.split(' ')
        # Iterar sobre cada token
        for w in l_tokens:
            # Incrementar frecuencia
            d_freq[w] = d_freq.get(w, 0) + 1
    
    return d_freq

def getFreqBernoulli(docs):
    # Diccionario tipo
    # palabra: frecuencia
    d_freq = {}
    
    # Iterar sobre cada 
    # documento
    for d_i in docs:
        # Obtener el conjunto
        # de palabras de d_i
        s_tokens = set(d_i.split(' '))
        # Iterar sobre cada token
        for w in s_tokens:
            # Incrementar frecuencia
            d_freq[w] = d_freq.get(w, 0) + 1
    return d_freq

def probMultinomial(d_words):
    multinomial_proba = {}
    
    # Denominador/Proba. total
    den = sum(d_words.values())
    
    # Probabilidad cond. de cada
    # palabra
    for w, freq in d_words.items():
        proba_cond = freq / den
        multinomial_proba[w] = proba_cond
    return multinomial_proba

def probBernoulli(d_words, N_ci=1):
    # N_ci es el denominador
    bernoulli_proba = {}
    
    # Probabilidad cond. de cada
    # palabra
    for w, freq in d_words.items():
        proba_cond = freq / N_ci
        bernoulli_proba[w] = proba_cond
    return bernoulli_proba

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'tweets_processed.csv'

# Leer tweets
df = pd.read_csv(i_f)
sexo = df['sexo'].unique()

# Recuperar documentos/tweets
# de cada categoría
d_multinomial = {}
d_bernoulli = {}
d_ndocs = {}
for c_i in sexo:
    # Tweets de c_i
    tweets = df[df['sexo'] == c_i]['texto'].tolist()
    
    # Obtener frecuencias de palabras
    # de acuerdo a Multinomial
    d_multinomial[c_i] = getFreqMultinomial(tweets)
    
    # Obtener frecuencias de palabras
    # de acuerdo a Bernoulli
    d_bernoulli[c_i] = getFreqBernoulli(tweets)
    
    # Número de documentos en
    # c_i
    d_ndocs[c_i] = len(tweets)
    
# Calcular probabilidades
# condicionales
multinomial_proba = {}
bernoulli_proba = {}
# Iterar sobre cada 
# categoría
for c_i in sexo:
    # Multinomial
    multinomial_proba[c_i] = probMultinomial(d_multinomial[c_i])
    # Bernoulli
    # Número de documentos 
    # en c_i
    N_ci = d_ndocs[c_i]
    bernoulli_proba[c_i] = probBernoulli(d_bernoulli[c_i], 
                                         N_ci=N_ci)

# Las 5 palabras con mayor probabilidad
# para cada sexo usando Multinomial
for c_i, d_prob in multinomial_proba.items():
    # Pasar probabilidades de cada palabra
    # a una tupla
    lista = [(v, w) for w, v in d_prob.items()]
    lista.sort(reverse=True)
    
    print(f'Para {c_i}')
    for v, w in lista[:5]:
        print(f'\t{w}: {v:.4f}')