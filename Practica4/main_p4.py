import os
import pandas as pd

from .AnalisisDatos import analisisExploratorioDatos
from .CargarDatos import cargarDatos
from .EntrenamientoModelos import entrenarModelos
from .Preprocesamiento import preprocesamiento
from .Config import *


def run():

    #Identificador del dataset "Energy Efficiency"
    id = 242
    dataset = cargarDatos(id)

    #La carpeta de figuras cuelga de la carpeta de salida, por lo que makedirs crea ambas.
    if generar_ficheros: os.makedirs(figures_exit, exist_ok=True)
    if datasets_100:
        pd.set_option('display.max_columns', None)
        pd.set_option('display.max_rows', 100)

    #=======================Análisis Exploratorio de Datos=======================#

    analisisExploratorioDatos(dataset,mostrar_en_terminal,generar_ficheros)

    #=======================Preprocesamiento de Datos=======================#

    dataset_preprocesado = preprocesamiento(dataset,mostrar_en_terminal,generar_ficheros)

    #=======================Entrenamiento de Modelos=======================#

    entrenarModelos(dataset_preprocesado,mostrar_en_terminal,generar_ficheros)
