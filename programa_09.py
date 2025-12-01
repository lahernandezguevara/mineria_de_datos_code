#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 22 09:04:21 2025

@author: jonathan

@description: Más sobre pandas
"""
import pandas as pd

w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)
# print(df)

# # Slicing
# # [inicio: final-1]
# print(df[0:3])
# print(df[0:50:10])

# ### Funciones ###
# # describe()
# # Resume las columnas numéricas,
# # proporcionando el número de 
# # registros, la media, std. dev.,
# # y el resumen de los cinco números
# print(df.describe())

# # Sobre una única columna
# print(df[['edad']].describe())

# # Dos columnas o más
# print(df[['edad', 'altura']].describe())
# print(df[:10][['edad', 'altura']].describe())


# # Diagrama de caja 
# # Agrupa los boxplots de todas las
# # columnas numéricas
# df.boxplot()

# # Para una columna
# df[['edad']].boxplot()

# # Para una columna
# df[['edad', 'altura']].boxplot()

# # Estadísticas
# # Media
# print(df['edad'].mean())

# # Mediana
# print(df['edad'].median())

# # Cuartiles
# print(df['edad'].quantile(0.25))
# print(df['edad'].quantile(0.50))
# print(df['edad'].quantile(0.75))

# # Dos o más variables
# print(df[['edad', 'altura']].median())
# print(df[['edad', 'altura']].quantile(0.50))

# # Con slicing
# print(df[0:50][['edad', 'altura']].median())
# print(df[0:100][['edad', 'altura']].quantile(0.50))
 
# # Método de ordenamiento
# # .sort_values(by=variable)
# # Regresar un nuevo dataFrame ordenado

# # Ascendente
# df_sorted = df.sort_values(by='semestre')
# df_sorted = df[:100].sort_values(by='semestre')

# # Descendente
# df_sorted = df[:100].sort_values(by='edad',
#                                  ascending=False)

# ## Filtros ##
# # Filtrar las observaciones de acuerdo
# # a una o más condiciones.
# # Regresa un tipo de dato Series, 
# # conteniendo valores False y True

# # Personas con una edad mayor a 23
# filtro_edad = (df['edad'] > 23)
# print(df[filtro_edad]['edad'])

# # Personas con una edad mayor a 23
# # y que sean mujeres
# filtro_c = (df['edad'] > 23) & (df['sexo'] == 'm')
# print(df[filtro_c][['edad', 'sexo']])

# filtro_semestre = (df['semestre'] > 9) & (df['sexo']=='h') 
# print(df[filtro_semestre]['edad'])

# # Filtrado de acuerdo a substrings
# filtro_gpt = (df['uso_ia'].str.contains('chatgpt'))
# print(df[filtro_gpt]['uso_ia'])

# df[filtro_gpt].describe()
# df[filtro_gpt][['edad']].boxplot()

# # Agrupar nuevamente después del 
# # filtrado
# df[filtro_gpt].boxplot(column='edad',
#                        by='sexo')

# # Gráficos de dispersión
# df[filtro_gpt].plot(x='edad', y='semestre',
#                     kind='scatter')

# # Histograma
# df.hist(bins = 6)
# df[['edad']].hist()
# df[filtro_gpt][['edad']].hist()

# df[filtro_gpt][['edad', 'altura']].hist()

# # Generar histogramas agrupados
# df[filtro_gpt][['edad', 'altura']].hist(bins=5, 
#                                         by=df['sexo'])

# 25/09/2025
# Conteo de valores nulos o NaN (not a number)
print(df.isnull().sum())

# Registros duplicados
print(df.duplicated().sum())

# Eliminar registros duplicados
df_processed = df.drop_duplicates()

# Eliminar registros donde exista un valor nulo
df_processed = df.dropna(subset=['sexo'])

# Llenar atributos de registros donde exista un valor nulo
df['sexo'] = df['sexo'].fillna('unknown')
