import pandas as pd
import numpy as np

import pandas as pd
import numpy as np

def detectarOutliers(dataset):

    # Solo las columnas numéricas tienen sentido para el IQR.
    numericas = dataset.select_dtypes(include="number")

    # Máscara booleana: True donde el valor es un outlier.
    mascara = pd.DataFrame(False, index=numericas.index, columns=numericas.columns)

    for atr in numericas.columns:
        Q1 = numericas[atr].quantile(0.25)
        Q3 = numericas[atr].quantile(0.75)
        IQR = Q3 - Q1

        limite_inferior = Q1 - 1.5 * IQR
        limite_superior = Q3 + 1.5 * IQR

        mascara[atr] = (numericas[atr] < limite_inferior) | (numericas[atr] > limite_superior)

    # Número de outliers por columna.
    total_outliers = mascara.sum()

    # Posiciones como pares (fila, columna).
    filas, columnas = np.where(mascara.values)
    pos_outliers = list(zip(filas.tolist(), columnas.tolist()))

    return total_outliers, pos_outliers