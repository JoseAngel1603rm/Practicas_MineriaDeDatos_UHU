import os
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from Practica3.estudiarParametros import estudiarParametros
from Utilidades import resultado

from .preprocesamiento import preprocesamientoDatos
from .CargarDatos import cargarDatos
from Practica3.analisisExploratorioDatos import analisisExploratorioDatos
from .Opciones import *

def parsearArray(texto):
    if not isinstance(texto, str):
        return np.asarray(texto, dtype=float)
    return np.array(texto.strip().strip('[]').split(), dtype=float)

def cargarParametros():
    mejores = pd.read_csv(best_params_exit)
    peores = pd.read_csv(worst_params_exit)
    for col in ['fpr', 'tpr']:
        mejores[col] = mejores[col].apply(parsearArray)
        peores[col] = peores[col].apply(parsearArray)
    return mejores, peores


def run():

    np.set_printoptions(threshold=sys.maxsize)

    #Identificador del dataset "Bank Marketing"
    id = 222
    dataUCML, dataset = cargarDatos(id)

    if generar_ficheros: os.makedirs(p3_exit, exist_ok=True)
    if datasets_100: 
        pd.set_option('display.max_columns', None)
        pd.set_option('display.max_rows', 100)

    #=======================Análisis Exploratorio de Datos=======================#
    
    if hacer_analisis_exploratorio or hacer_todo: analisisExploratorioDatos(dataUCML,dataset,mostrar_en_terminal,generar_ficheros)

    #=======================Preprocesamiento de Datos=======================#

    if hacer_preprocesado or hacer_todo: 
        dataset_preprocesado = preprocesamientoDatos(dataset,mostrar_en_terminal,generar_ficheros)

    #=======================Estudio parámetros=======================#

    if hacer_analisis_parametros or hacer_todo: 

        if os.path.exists(preprocessed_exit):
            dataset_preprocesado = pd.read_csv(preprocessed_exit)
        else:
            dataset_preprocesado = preprocesamientoDatos(dataset,mostrar_en_terminal,generar_ficheros)

        if os.path.exists(best_params_exit) and os.path.exists(worst_params_exit):
            mejores_parametros, peores_parametros = cargarParametros()
        else:
            mejores_parametros, peores_parametros = estudiarParametros(dataset_preprocesado)
            mejores_parametros = pd.DataFrame(mejores_parametros, columns=["param1","param2","param3","precision","recall","f1","fpr","tpr","auc","conf_mtrx"])
            peores_parametros = pd.DataFrame(peores_parametros, columns=["param1","param2","param3","precision","recall","f1","fpr","tpr","auc","conf_mtrx"])
        
        #np.savez(roc_params_exit,fpr=mejores_parametros['fpr'],tpr=mejores_parametros['tpr'])
        #curvaROC = np.load(roc_params_exit, allow_pickle=True)
        #mejores_parametros['tpr'] = list(curvaROC['tpr'])
        #mejores_parametros['fpr'] = list(curvaROC['fpr'])

        resultado(p3_exit,"mejores_parametros.txt",mejores_parametros,mostrar_analisis_parametros,generar_ficheros)
        resultado(p3_exit,"peores_parametros.txt",peores_parametros,mostrar_analisis_parametros,generar_ficheros)
        if generar_ficheros: 
            mejores_parametros.to_csv(best_params_exit,index=False)
            peores_parametros.to_csv(worst_params_exit,index=False)    

    #=======================Visualización=======================#

    if generar_barras:

        modelos = [DECISION_TREE,RANDOM_FOREST,GRADIENT_BOOSTING]

        if not os.path.exists(p3_exit + "/Figuras"):
            os.makedirs(p3_exit + "/Figuras", exist_ok=True)

        if not hacer_analisis_parametros and not hacer_todo:
            if os.path.exists(best_params_exit) and os.path.exists(worst_params_exit):
                mejores_parametros, peores_parametros = cargarParametros()
            else:
                print("No se han encontrado los ficheros de mejores y peores parámetros. Por favor, ejecute el análisis de parámetros primero.")
                return
            
        for i in modelos:

            metricas = ['precision','recall','F1-score','AUC']
            valores_mejor = [mejores_parametros.at[i,'precision'],mejores_parametros.at[i,'recall'],mejores_parametros.at[i,'f1'],mejores_parametros.at[i,'auc']] 
            valores_peor = [peores_parametros.at[i,'precision'],peores_parametros.at[i,'recall'],peores_parametros.at[i,'f1'],peores_parametros.at[i,'auc']]

            x = np.arange(len(metricas))
            ancho = 0.35

            fig, ax = plt.subplots()
            barras1 = ax.bar(x - ancho/2, valores_mejor, ancho, label='Mejores parametros', color='skyblue')
            barras2 = ax.bar(x + ancho/2, valores_peor, ancho, label='Peores parametros', color='orange')

            # Etiquetas y títulos
            ax.set_xlabel('Métricas')
            ax.set_ylabel('Valores')
            if(i==DECISION_TREE):
                model = 'Arbol de decisión.'
            elif(i==RANDOM_FOREST):
                model = 'Random Forest.'
            else:
                model = 'Gradient Boosting.'
            ax.set_title('Comparación de métricas para ' + model)
            ax.set_xticks(x)
            ax.set_xticklabels(metricas)
            ax.legend()

            if mostrar_en_terminal: plt.show()
            if generar_ficheros: plt.savefig(p3_exit + "/Figuras/" + "barras_" + model.replace(".", "").replace(" ", "_") + ".png")
            plt.close(fig)

    if generar_curva_roc:

        if not os.path.exists(p3_exit + "/Figuras"):
            os.makedirs(p3_exit + "/Figuras", exist_ok=True)

        if not hacer_analisis_parametros and not hacer_todo:
            if os.path.exists(best_params_exit) and os.path.exists(worst_params_exit):
                mejores_parametros, peores_parametros = cargarParametros()
            else:
                print("No se han encontrado los ficheros de mejores y peores parámetros. Por favor, ejecute el análisis de parámetros primero.")
                return

        modelos = [DECISION_TREE,RANDOM_FOREST,GRADIENT_BOOSTING]
        colores = ['blue', 'green', 'orange']
        for i in modelos:
            tpr = mejores_parametros.loc[i,'tpr']
            fpr = mejores_parametros.loc[i,'fpr']
            if(i==DECISION_TREE):
                model = 'Arbol de decisión.'
            elif(i==RANDOM_FOREST):
                model = 'Random Forest.'
            else:
                model = 'Gradient Boosting.'
            plt.plot(fpr,tpr,color=colores[i], label=model)

        plt.legend()
        if generar_ficheros: plt.savefig(p3_exit + "/Figuras/" + "curva_roc.png")
        if mostrar_en_terminal: plt.show()