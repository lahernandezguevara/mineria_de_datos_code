#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 08:48:37 2025

@author: jonathan

@description: Tomando como base el
ejercicio previo.

Incluir en la función get_bins el
procedimiento para dividir los datos
dentro de los bins. 

Graficar el histograma.
"""
import matplotlib.pyplot as plt
import pandas as pd

def get_bins(values, n_bins=5):
    # 1. Rango
    mini = values[0]
    maxi = values[-1]
    rango = maxi - mini
    
    # 2. Tamaño de bins
    size = rango / n_bins
    
    # 3. Límites inf. y sup.
    lim_bins = []
    l_inf = mini
    l_sup = mini + size
    
    # Forma 1
    # for i in range(n_bins):
    #     l_temp = (l_inf, l_sup)
    #     lim_bins.append(l_temp)        
    #     l_inf = l_sup
    #     l_sup += size 
    
    # # Forma 2
    # lim_bins = [(mini+i*size, mini+(1+i)*size) 
    #             for i in range(n_bins)]
    
    lim_bins = [(l_inf+i*size, l_sup+i*size) 
                for i in range(n_bins)]
    
    # 4. Separando los datos en los
    # bins
    # bins = []
    
    ## Forma 1 ##
    # for inf_b, sup_b in lim_bins[:]:
    #     temp = []
         
    #     for v in values:
    #         if v >= inf_b and v < sup_b:
    #             temp.append(v)
                
    #         if sup_b == maxi and v == sup_b:
    #             temp.append(v)
    
    ## Forma 2 ##
    # Para los primeros n-1 bins
    # for inf_b, sup_b in lim_bins[:-2]:
    #     temp = []
    #     for v in values:
    #         if v >= inf_b and v < sup_b:
    #             temp.append(v)                
    #     bins.append(temp)
    
    # # Para el último bin
    # temp = []
    # for v in values:
    #     if v >= lim_bins[-1][0] and v <= lim_bins[-1][-1]:
    #         temp.append(v)
    # bins.append(temp)
    
    ## Forma 3 ##
    bins = [[]]
    i = 0
    l_sup = mini + size
    for v in values:
        # Pasar al siguiente bin
        # siempre y cuando no haya 
        # llegado al último bin
        if v >= l_sup and i < n_bins-1:
            l_sup += size
            i += 1
            bins.append([])
        if v < l_sup or i == n_bins-1:
            bins[i].append(v)
    
    ## Forma de Andrade ##
    # i = 0
    # bins = [[]]
    # for j, v in enumerate(values):
    #     if len(bins) < n_bins:
    #         if v < l_sup:
    #             bins[i].append(v)
    #         else:
    #             l_sup += size
    #             i += 1
    #             bins.append([])
    #     else:
    #         # bins[-1].append(values[j-1])
    #         bins[-1].extend(values[j-1:])
    #         break
            
    return lim_bins, bins

def var_std(values):
    n = len(values)
    avg = sum(values) / len(values)
    var = 0
    for val in values:
        var += (val - avg)**2
    var /= (n-1)
    
    # var = [(val - avg)**2 for val in values]
    # var = sum(var) / (n-1)
    
    std = var**0.5
    return var, std

def trimm_data(values, p=10):
    n = len(values)
    k = int(p*n / 100)
    return values[k:n-k]

def outliers(values, q1, q3):
    iqr = q3 - q1
    uif = q3 + 1.5 * iqr
    lif = q1 - 1.5 * iqr
    
    print(f'IQR: {iqr:.2f}')
    print(f'UIF: {uif:.2f}')
    print(f'LIF: {lif:.2f}')
    
    # Whisker inferior y whisker
    # superior
    for v in values:
        if v >= lif:
            lw = v
            break
    for v in values[::-1]:
        if v <= uif:
            uw = v
            break
    
    print(f'Whisker inferior: {lw:.2f}')
    print(f'Whisker superior: {uw:.2f}')
    
    # Outliers
    outs = [v for v in values 
                if v<lw or v>uw]
    
    print(f'Outliers: {outs}')
    return 

def cuartil(values, q):
    n = len(values)
    p_q = q * (n-1) / 4
    
    p = int(p_q)
    val = values[p] + (p_q-p)*(values[p+1]-values[p]) 
    return val

def five_number_summary(values):
    # Mínimo y máximo
    mini = values[0]
    maxi = values[-1]
    
    # Q1, Q2, Q3
    q1 = cuartil(values, 1)
    q2 = cuartil(values, 2)
    q3 = cuartil(values, 3)
    return mini, q1, q2, q3, maxi

def resumen(df, var, w_d):
    values = df[var].tolist()
    
    # Ordenar values en forma
    # ascendente
    s_values = sorted(values)
    # s_values = trimm_data(sorted(values),
    #                       p=5)
    
    # Resumen de los cinco números
    fns = five_number_summary(s_values)
    
    print(f'Mínimo: {fns[0]:.2f}')
    print(f'Q1: {fns[1]:.2f}')
    print(f'Q2: {fns[2]:.2f}')
    print(f'Q3: {fns[3]:.2f}')
    print(f'Máximo: {fns[-1]:.2f}')
    
    # IQR, UIF, LIF, whiskers y 
    # outliers
    outliers(s_values, fns[1], fns[3])
    
    # Media aritmética
    avg = sum(s_values) / len(s_values)
    print(f'Media: {avg:.2f}')
    
    # Desviación estándar y C. V.
    _, std = var_std(s_values)
    cv = std / avg
    print(f'Desviación estándar: {std:.2f}')
    print(f'C. V.: {cv:.2f}')
    
    # Bins para generar histograma
    l_bins, bins = get_bins(s_values, n_bins=5)
    print(l_bins)
    # Boxplot
    # plt.figure()
    # plt.boxplot(s_values)
    # plt.title(f'Variable {var}')
    # plt.ylabel(var)
    # plt.savefig(w_d+f'{var}_boxplot.pdf')
    
    # Histograma
    plt.figure()
    plt.hist(s_values, bins=5)
    plt.title(f'Variable {var}')
    plt.ylabel('Frecuencia')
    plt.savefig(w_d+f'{var}_histograma.pdf')
    return

# Directorio de trabajo
w_d = '/Users/jonathan/Library/CloudStorage/OneDrive-UniversidaddeGuanajuato/UG/DIE/profesor_invitado/2025_AD/MD/data/'
i_f = w_d + 'info_estudiantes.csv'

# Archivo en forma de DataFrame
df = pd.read_csv(i_f)

# Lista de variables
l_v = ['edad', 'altura', 'peso',
       'semestre']
# l_v = ['edad']

for v in l_v:
    print('='*30)
    print(v)
    resumen(df, v, w_d+'graficos/')

### Notas ###
# Diferente número de bins va a
# producir un cambio en la distribución

# Cambiando la distribución se
# revelan diferentes propiedades 
# de los datos (brechas o posibles
# outliers)

# No hay un número de bins que sea
# el perfecto.

# En general, las variables de 
# estatura, peso y edad se aproximan
# a una distribución normal

# Por otro lado, la variable semestre
# se aproxima a una distribución
# uniforme.

