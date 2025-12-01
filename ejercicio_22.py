#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 27 08:40:59 2025

@author: jonathan

@description: Leer el archivo CSV que 
contiene los tweets recolectados y
hacer lo siguiente:
    
    - Convertir los tweets a lista.
    - Transformar cada tweet a minúsculas.
    - Separar cada publicación en tokens.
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
