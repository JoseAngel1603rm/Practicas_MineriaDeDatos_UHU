from matplotlib import pyplot as plt
import pandas as pd
from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from .Config import *
from Utilidades import *

from .AnalizarParametros import analizarParametros
from .EvaluarModelo import evaluarModelo
from .visualizarDispersion import visualizarDispersion
from .resultadoFigura import resultadoFigura

def mejorIndice(metricas):
    mse = list()
    for metr in metricas:
        mse.append(metr[MSE])
    return mse.index(min(mse))

def graficarRealesVsPredichos(Y_test, pred, nombre, prefijo, terminal, fichero):

    plt.scatter(Y_test.values, pred, alpha=0.6)
    #El primer argumento de plot referencia a los valores de las posiciones X de los puntos
    #que formarán la recta, el segundo argumento hace lo mismo para la Y.
    #Usando los mismos valores (min) para un punto y los mismos valores (max) para el otro, se
    #consigue una recta de 45º donde se sitúan los puntos x=y, es decir, las predicciones iguales al valor real
    #o las predicciones correctas.
    plt.plot([min(Y_test.values), max(Y_test.values)],
             [min(Y_test.values), max(Y_test.values)], color='red', linestyle='--')
    plt.title('Predicciones de ' + nombre + ' vs Reales')
    plt.xlabel('Valores Reales')
    plt.ylabel('Predicciones')
    plt.grid(True)
    resultadoFigura(figures_exit,prefijo + nombre + ".png",terminal,fichero)

def entrenarModelos(dataset,mostrar_en_terminal,generar_ficheros):

    #Establezco una semilla para el split y los modelos que la requieran y obtener así el mismo resultado siempre.
    semilla = 777
    input = dataset.drop('Y1',axis=1)
    input = input.drop('Y2',axis=1)
    output = dataset[['Y1']]

    #=======================Entrenamiento=======================#

    #80% training y 20% test
    X_train, X_test, Y_train, Y_test = train_test_split(input, output, train_size=0.8, random_state=semilla)

    lr = LinearRegression()
    lasso = Lasso()
    ridge = Ridge()
    dt = DecisionTreeRegressor(random_state=semilla)
    rna = MLPRegressor(random_state=semilla)
    svm = SVR()

    #Listo los nombres de los modelos para poder acceder a estos en los siguientes bloques de código.
    #El orden de esta lista debe coincidir con el de la lista de modelos.
    columnas = ['LR','Lasso','Ridge','Tree','RNA','SVM']
    modelos = [lr, lasso, ridge, dt, rna, svm]

    #Entrenamiento de los modelos con el conjunto training
    for modelo in modelos:
        modelo.fit(X_train,Y_train)

    #Calculo todas las predicciones con el conjunto de test
    predicciones = list()
    for modelo in modelos:
        predicciones.append(modelo.predict(X_test))

    #=======================Evaluación=======================#

    #Obtengo las métricas de evaluación de cada modelo entrenado.
    # [MSE, RMSE, MAE y R2 (coef. determinación)]
    evaluaciones = []
    for i,pred in enumerate(predicciones):
        ev = evaluarModelo(Y_test, pred)
        evaluaciones.append(ev)

    #Organizo las métricas de todos los modelos en un dataset para mostrarlas y guardarlas con 'resultado'.
    tabla_evaluaciones = list()
    for i,ev in enumerate(evaluaciones):
        tabla_evaluaciones.append([columnas[i],ev[MSE],ev[RMSE],ev[MAE],ev[R2]])
    tabla_evaluaciones = pd.DataFrame(tabla_evaluaciones, columns=["modelo","mse","rmse","mae","r2"])
    resultado(p_exit,"evaluacion_modelos.txt",tabla_evaluaciones,mostrar_en_terminal,generar_ficheros)

    #Almaceno el MSE de cada modelo, localizado en la primera posición del array de métricas de evaluación
    MSEs = []
    for eval in evaluaciones:
        MSEs.append(eval[MSE])

    #Selecciono el mejor modelo en base al MSE ya que es la métrica más común
    #y en el enunciado preguntan por el mejor modelo respecto al MSE, es decir, el de menor MSE.
    mejor_modelo = columnas[MSEs.index(min(MSEs))]

    #=======================Hiperparámetros=======================#

    if(hiperparametros):
        #A excepción del learning_rate, que tiene todos sus valores posibles, la selección de
        #valores del resto de parámetros es arbitraria.
        profundidad_arbol = [1,10,20,25]
        alpha = [0.1,0.5,0.9]
        learning_rate = ['constant', 'invscaling', 'adaptive']
        tam_red = [100,300,500]

        #ESTUDIO DE LOS HIPERPARÁMETROS
        param_tree,metr_tree = analizarParametros(profundidad_arbol,'.',input,output,DECISION_TREE)
        indice_mejor = mejorIndice(metr_tree)
        mejor_par1 = param_tree[indice_mejor]
        mejor_eva1 = metr_tree[indice_mejor]

        param_red,metr_red = analizarParametros(tam_red,learning_rate,input,output,RED_NEURONAL)
        indice_mejor = mejorIndice(metr_red)
        mejor_par2 = param_red[indice_mejor]
        mejor_eva2 = metr_red[indice_mejor]

        param_lasso,metr_lasso = analizarParametros(alpha,'.',input,output,LASSO)
        indice_mejor = mejorIndice(metr_lasso)
        mejor_par3 = param_lasso[indice_mejor]
        mejor_eva3 = metr_lasso[indice_mejor]

        param_ridge,metr_ridge = analizarParametros(alpha,'.',input,output,RIDGE)
        indice_mejor = mejorIndice(metr_ridge)
        mejor_par4 = param_ridge[indice_mejor]
        mejor_eva4 = metr_ridge[indice_mejor]

        #Organizo los mejores parámetros y sus métricas en un dataset.
        #Uso '.' en el segundo parámetro de los modelos que solo tienen uno.
        mejores_hiperparametros = list()
        mejores_hiperparametros.append(["Decision Tree",mejor_par1[PAR1],'.',mejor_eva1[MSE],mejor_eva1[RMSE],mejor_eva1[MAE],mejor_eva1[R2]])
        mejores_hiperparametros.append(["Red neuronal",mejor_par2[PAR1],mejor_par2[PAR2],mejor_eva2[MSE],mejor_eva2[RMSE],mejor_eva2[MAE],mejor_eva2[R2]])
        mejores_hiperparametros.append(["Lasso",mejor_par3[PAR1],'.',mejor_eva3[MSE],mejor_eva3[RMSE],mejor_eva3[MAE],mejor_eva3[R2]])
        mejores_hiperparametros.append(["Ridge",mejor_par4[PAR1],'.',mejor_eva4[MSE],mejor_eva4[RMSE],mejor_eva4[MAE],mejor_eva4[R2]])
        mejores_hiperparametros = pd.DataFrame(mejores_hiperparametros, columns=["modelo","param1","param2","mse","rmse","mae","r2"])
        resultado(p_exit,"mejores_hiperparametros.txt",mejores_hiperparametros,mostrar_en_terminal,generar_ficheros)

    #=======================Residuos=======================#

    if(residuos):
        #Calculo los residuos (real - predicho) de cada modelo.
        #Uso otro nombre para el dataset de residuos para no pisar la bandera 'residuos' de Config.
        df_residuos = pd.DataFrame()
        for i,pred in enumerate(predicciones):
            df_residuos[columnas[i]] = Y_test.values.flatten() - pred.flatten()

        visualizarDispersion(df_residuos,True,mostrar_en_terminal,generar_ficheros,"residuos_")

        #RESIDUOS DEL MEJOR MODELO
        visualizarDispersion(pd.DataFrame(df_residuos[mejor_modelo]),True,mostrar_en_terminal,generar_ficheros,"residuos_mejor_")

    #=======================Reales vs predichos=======================#

    if(realesVsPredichos):
        for i, pred in enumerate(predicciones):
            graficarRealesVsPredichos(Y_test, pred, str(columnas[i]), "reales_vs_predichos_", mostrar_en_terminal, generar_ficheros)

        #REALES VS PREDICHOS DEL MEJOR MODELO
        mejor_index = columnas.index(mejor_modelo)
        graficarRealesVsPredichos(Y_test, predicciones[mejor_index], str(columnas[mejor_index]), "reales_vs_predichos_mejor_", mostrar_en_terminal, generar_ficheros)

    #=======================Comparación MSE=======================#

    if(comparacion):
        #Diagrama de barras para comparar el error MSE de los modelos
        plt.bar(columnas, MSEs, color='orange', edgecolor='black')
        plt.title('Comparación de MSE entre Modelos', fontsize=16)
        plt.xlabel('Modelos', fontsize=14)
        plt.ylabel('MSE', fontsize=14)
        plt.tight_layout()
        resultadoFigura(figures_exit,"comparacion_mse.png",mostrar_en_terminal,generar_ficheros)
