import pandas as df

from .hallarValoresAusentes import hallarValoresAusentes
from .detectarOutliers import detectarOutliers


def tratamientoAusentes(dataset):
    
    atributos = dataset.columns
    num_instancias = len(dataset)

    num_null, pos_null  = hallarValoresAusentes(dataset)
    num_out, pos_out  = detectarOutliers(dataset)

    for atr in atributos:

        if(num_null[atr]/num_instancias > 0.8):
            dataset.drop(atr, axis=1, inplace=True)
        else:
            dato = 0
            if(not df.api.types.is_integer_dtype(dataset[atr])):
                dato = dataset[atr].mode()[0]
            elif (df.api.types.is_integer_dtype(dataset[atr]) and num_out[atr]/num_instancias > 0.05):
                dato = dataset[atr].median()
            else:
                dato = dataset[atr].mean()
                
            indices_null = pos_null[atr][0]
            for i in indices_null:
                dataset.loc[i,atr] = dato
