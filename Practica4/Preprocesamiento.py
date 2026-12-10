import pandas as pd
from sklearn.discriminant_analysis import StandardScaler
from .Config import *
from Utilidades import *


def preprocesamiento(dataset,mostrar_en_terminal,generar_ficheros):

    #Estandarización de las variables numéricas
    estandarizador = StandardScaler()

    #No queremos estandarizar las variables de salida, así que las guardo aparte y las elimino del dataset.
    salida = dataset[['Y1','Y2']]
    dataset.drop(['Y1'],axis=1,inplace=True)
    dataset.drop(['Y2'],axis=1,inplace=True)

    #Aplico la transformación
    estandarizador.fit(dataset)
    atr_estandarizados = estandarizador.transform(dataset)

    #Creo un nuevo dataset estandarizado y le devuelvo las variables de salida.
    dataset_standard = pd.DataFrame(atr_estandarizados,columns=dataset.columns)
    dataset[['Y1','Y2']] = salida
    dataset_standard[['Y1','Y2']] = salida

    #Selección de variables
    '''
    - Anteriormente se vieron las variables mejor correlacionadas con la salida.
    - Selecciono las variables con una correlación mayor a 0.5 o menor a -0.5.
    '''
    dataset_preprocesado = dataset_standard[['X1','X2','X4','X5','Y1','Y2']]

    resultado(p_exit,"preprocesamiento_datos.txt",dataset_preprocesado,mostrar_en_terminal,generar_ficheros)
    if generar_ficheros: dataset_preprocesado.to_csv(preprocessed_exit,index=False)

    return dataset_preprocesado
