import numpy as np
import pandas as pd

def hallarValoresAusentes(dataset):

    #Obtengo la matriz binaria que indica qué celdas son nulas y cuáles no.
    mtrz_bin = dataset.isnull()

    #Uso la función sum() para sumar todos los valores True (1) y así obtener el número
    #de valores ausentes por columna.
    num_ausentes = mtrz_bin.sum()

    #Obtengo una lista que representa los indices de las filas con valores nulos
    #en cada uno de los atributos.
    indices_nulos = []
    for col in dataset.columns:
        indices_nulos.append(dataset.index[dataset[col].isnull()].tolist())

    #Transformo la estructura anterior en dataset para acomodar los accesos.
    posiciones = pd.DataFrame([indices_nulos], columns=dataset.columns)

    return num_ausentes, posiciones