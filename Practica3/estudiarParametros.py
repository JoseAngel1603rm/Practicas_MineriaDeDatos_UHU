from .analisisParametros import analizarParametros
from .Opciones import *

def mejorIndice(metricas):
    f1s = list()
    for metr in metricas:
        f1s.append(metr[F1])
    return f1s.index(max(f1s))

def peorIndice(metricas):
    f1s = list()
    for metr in metricas:
        f1s.append(metr[F1])
    return f1s.index(min(f1s))

def estudiarParametros(dataset_standard):

    input = dataset_standard.drop('y',axis=1)
    output = dataset_standard['y']

    #PARAMETROS SELECCIONADOS
    #Decision tree:
    criterio = ['gini', 'entropy']
    profundidades_tree = [1,10,20]

    #Random forest:
    profundidades = [1,10,20]
    num_estimadores = [50,100,200,500] 
    max_atr = [5,10,15,20]

    #Gradient boosting:
    #Voy a probar los mismos valores que en Random Forest


    mejores_parametros = list()
    peores_parametros = list()

    #DECISION TREE
    parametros1, metricas1 = analizarParametros(profundidades_tree,criterio,'.',input,output,DECISION_TREE,0.7)
    indice_mejor = mejorIndice(metricas1)
    mejor_par = parametros1[indice_mejor]
    mejor_metr = metricas1[indice_mejor]
    indice_peor = peorIndice(metricas1)
    peor_par = parametros1[indice_peor]
    peor_metr = metricas1[indice_peor]
    mejores_parametros.append([mejor_par[PAR1],mejor_par[PAR2],'.',mejor_metr[PRECISION],mejor_metr[RECALL],mejor_metr[F1],mejor_metr[ROC],mejor_metr[ROC+1],mejor_metr[ROC+2], mejor_metr[CONF_MATRIX]])
    peores_parametros.append([peor_par[PAR1],peor_par[PAR2],'.',peor_metr[PRECISION],peor_metr[RECALL],peor_metr[F1],peor_metr[ROC],peor_metr[ROC+1],peor_metr[ROC+2], peor_metr[CONF_MATRIX]])

    #RANDOM FOREST
    parametros2, metricas2 = analizarParametros(profundidades,num_estimadores,max_atr,input,output,RANDOM_FOREST,0.7)
    indice_mejor = mejorIndice(metricas2)
    mejor_par = parametros2[indice_mejor]
    mejor_metr = metricas2[indice_mejor]
    indice_peor = peorIndice(metricas2)
    peor_par = parametros2[indice_peor]
    peor_metr = metricas2[indice_peor]
    mejores_parametros.append([mejor_par[PAR1],mejor_par[PAR2],mejor_par[PAR3],mejor_metr[PRECISION],mejor_metr[RECALL],mejor_metr[F1],mejor_metr[ROC],mejor_metr[ROC+1],mejor_metr[ROC+2], mejor_metr[CONF_MATRIX]])
    peores_parametros.append([peor_par[PAR1],peor_par[PAR2],peor_par[PAR3],peor_metr[PRECISION],peor_metr[RECALL],peor_metr[F1],peor_metr[ROC],peor_metr[ROC+1],peor_metr[ROC+2], peor_metr[CONF_MATRIX]])

    #GRADIENT BOOSTING
    parametros3, metricas3 = analizarParametros(profundidades,num_estimadores,max_atr,input,output,GRADIENT_BOOSTING,0.7)
    indice_mejor = mejorIndice(metricas3)
    mejor_par = parametros3[indice_mejor]
    mejor_metr = metricas3[indice_mejor]
    indice_peor = peorIndice(metricas3)
    peor_par = parametros3[indice_peor]
    peor_metr = metricas3[indice_peor]
    mejores_parametros.append([mejor_par[PAR1],mejor_par[PAR2],mejor_par[PAR3],mejor_metr[PRECISION],mejor_metr[RECALL],mejor_metr[F1],mejor_metr[ROC],mejor_metr[ROC+1],mejor_metr[ROC+2], mejor_metr[CONF_MATRIX]])
    peores_parametros.append([peor_par[PAR1],peor_par[PAR2],peor_par[PAR3],peor_metr[PRECISION],peor_metr[RECALL],peor_metr[F1],peor_metr[ROC],peor_metr[ROC+1],peor_metr[ROC+2], peor_metr[CONF_MATRIX]])
    
    print("===================== RESULTADOS DECISION TREE =====================")
    for i in range(len(metricas1)):
        print(parametros1[i][PAR1],parametros1[i][PAR2],'.',metricas1[i][PRECISION],metricas1[i][RECALL],metricas1[i][F1])
    
    print("===================== RESULTADOS RANDOM FOREST =====================")
    for i in range(len(metricas2)):
        print(parametros2[i][PAR1],parametros2[i][PAR2],parametros2[i][PAR3],metricas2[i][PRECISION],metricas2[i][RECALL],metricas2[i][F1])

    print("===================== RESULTADOS GRADIENT BOOSTING =====================")
    for i in range(len(metricas3)):
        print(parametros3[i][PAR1],parametros3[i][PAR2],parametros3[i][PAR3],metricas3[i][PRECISION],metricas3[i][RECALL],metricas3[i][F1])

    return mejores_parametros, peores_parametros