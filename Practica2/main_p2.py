from .CargarDatos import cargarDatos
from Utilidades import *
from .Opciones import *
import pandas as pd
import numpy as np
import os
from matplotlib import pyplot as plt



def run():

    
    if dataset_completo: pd.set_option('display.max_rows', None)
    if generar_ficheros: os.makedirs(p2_exit, exist_ok=True)

    #===========Importación del dataset============#
    dataset_id = 45
    dataset, input, output = cargarDatos(dataset_id)

    #===========Mostrar dataset============#
    if incluir_dataset_completo or incluir_todo:
        print("#==========Mostrar dataset==========#")
        resultado(p2_exit, "0_datasetCompleto.txt", dataset, mostrar_en_terminal, generar_ficheros)

    #==========Detección de valores nulos==========#
    if incluir_valores_nulos or incluir_todo:
        valores_nulos = dataset.isnull().sum()
        print("#==========Detección de valores nulos==========#")
        resultado(p2_exit, "1_valores_nulos.txt", valores_nulos, mostrar_en_terminal, generar_ficheros)

    #=======Muestra de valores estadísticos========#
    if incluir_valores_estadísticos or incluir_todo:
        valores_estadisticos = dataset.describe()
        pd.set_option('display.max_columns', None)
        print("#=======Muestra de valores estadísticos========#")
        resultado(p2_exit, "2_valores_estadisticos.txt", valores_estadisticos, mostrar_en_terminal, generar_ficheros)

    #===========Diagramas de frecuencia============#
    if ver_histogramas or incluir_todo:
        atributos = list(dataset.columns)

        #Numero de filas/ejemplos del dataset
        num_ejemplos = dataset.shape[0]

        if generar_ficheros: os.makedirs(histo_exit, exist_ok=True)
        for atr in atributos:
            dataset[atr].hist(bins = 20, grid = True, edgecolor = 'black') #Bins: numero de intervalos/grupos del histograma
            plt.xlabel('Valores del atributo')
            plt.ylabel('Frecuencia')
            plt.title('Histograma de ' + atr)
            if mostrar_en_terminal: plt.show()
            if generar_ficheros: plt.savefig(histo_exit + "/" + "histograma_"+atr+".png")

    #===========Discretizar variable=============#
    if incluir_edad_discretizada or incluir_todo:
        print("#===========Discretizar variable=============#")
        intervalos = [20, 45, 65, 80]
        labels = ["Adulto", "Mediana edad", "Tercer edad"]

        edad_discretizada = pd.cut(dataset['age'], bins = intervalos, labels = labels)

        resultado(p2_exit, "3_edad_discretizada.txt", edad_discretizada, mostrar_en_terminal, generar_ficheros)

    #============Variable calculada==============#
    if incluir_variable_calculada or incluir_todo:
        print("#============Variable calculada==============#")
        dataset['chol_age_ratio'] = dataset['chol'] / dataset['age']
        resultado(p2_exit, "4_variable_calculada.txt", input['chol_age_ratio'], mostrar_en_terminal, generar_ficheros)

    #==========Normalización variable============#
    if incluir_normalizacion or incluir_todo:
        print("#==========Normalización variable============#")
        var = 'oldpeak'
        normalizacion = (dataset[var] - dataset[var].min())/(dataset[var].max() - dataset[var].min())

        resultado(p2_exit, "5_normalizacion.txt", normalizacion, mostrar_en_terminal, generar_ficheros)

    #=========Estandarización variable===========#

    if incluir_estandarizacion or incluir_todo:
        print("#=========Estandarización variable===========#")
        var = 'oldpeak'
        media = dataset[var].mean()
        desviacion = dataset[var].std()
        estandarizacion = (dataset[var] - media)/desviacion
        resultado(p2_exit, "6_estandarizacion.txt", estandarizacion, mostrar_en_terminal, generar_ficheros)

    #===========Selección de muestras============#

    if incluir_muestreo_aleatorio_simple or incluir_todo:
        #Muestreo aleatorio simple
        print("#===========Muestreo aleatorio simple============#")
        tam_muestra = 30
        muestreo = dataset.sample(tam_muestra)
        resultado(p2_exit, "7_muestreo_aleatorio_simple.txt", muestreo, mostrar_en_terminal, generar_ficheros)
    
    if incluir_muestreo_aleatorio_estratificado or incluir_todo:
        #Muestreo aleatorio estratificado
        print("#===========Muestreo aleatorio estratificado============#")
        valores_target = dataset['num'].unique()
        tam_muestra = 6
        muestreo = pd.DataFrame()

        for valor in valores_target:
            inst_select = dataset[dataset['num'] == valor].sample(tam_muestra)
            muestreo = pd.concat([muestreo,inst_select])    

        resultado(p2_exit, "8_muestreo_aleatorio_estratificado.txt", muestreo, mostrar_en_terminal, generar_ficheros)

    #==========Selección de atributos===========#

    if incluir_seleccion_aleatoria or incluir_todo:
        #Aleatorio
        print("#==========Selección de atributos aleatorios===========#")
        atributos = input.columns
        num_atrib = 4
        random_atrib = np.random.choice(atributos, size=num_atrib)
        seleccion = dataset[random_atrib]
        resultado(p2_exit, "9_seleccion_aleatoria.txt", seleccion, mostrar_en_terminal, generar_ficheros)

    if incluir_seleccion_heuristica or incluir_todo:
        #Empleando una heurística, los atributos mejor correlacionados con el atributo clase
        print("#==========Selección de atributos por heurística===========#")
        correlaciones = dataset.corr()
        correlaciones_con_salida = pd.Series(correlaciones['num']).sort_values(ascending=False)
    

        num_atrib = 5
        mejores_correlaciones = correlaciones_con_salida.drop('num').head(5)
        mejores_atrib = list(mejores_correlaciones.index)

        seleccion = dataset[mejores_atrib]
        resultado(p2_exit, "10_seleccion_heuristica.txt", seleccion, mostrar_en_terminal, generar_ficheros)
