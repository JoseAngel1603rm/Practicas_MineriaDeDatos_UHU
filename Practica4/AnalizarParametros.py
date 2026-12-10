from sklearn.linear_model import Lasso, Ridge
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.tree import  DecisionTreeRegressor
from .Config import *
from .EvaluarModelo import evaluarModelo


def analizarParametros(par1,par2,input,output,modelo):

    parametros = list()
    metricas = list()
    semilla = 77

    #Quiero predecir las iteraciones totales para llevar un seguimiento del progreso
    #durante la ejecución en %
    if(modelo == RED_NEURONAL):
        it_totales = len(par1)*len(par2)
    else:
        it_totales = len(par1)

    iteraciones = 0
    for p1 in par1:
        #Si el modelo es la red neuronal, se ejecuta otro for para el segundo parámetro.
        if(modelo == RED_NEURONAL):
            for p2 in par2:
                iteraciones += 1
                X_train, X_test, Y_train, Y_test = train_test_split(input, output, train_size=0.8, random_state=semilla)
                print("Estudiando red neuronal... ("+str(int((iteraciones/it_totales)*100))+"%)")
                model = MLPRegressor(hidden_layer_sizes=p1, learning_rate=p2)
                model.fit(X_train,Y_train)
                predicciones = model.predict(X_test)
                resultados = evaluarModelo(Y_test,predicciones)
                parametros.append([p1,p2])
                metricas.append(resultados)
        else:
            iteraciones += 1
            X_train, X_test, Y_train, Y_test = train_test_split(input, output, train_size=0.8, random_state=semilla)
            if(modelo == DECISION_TREE):
                print("Estudiando Decision Tree... ("+str(int((iteraciones/it_totales)*100))+"%)")
                model = DecisionTreeRegressor(max_depth=p1)
            elif(modelo == LASSO):
                print("Estudiando Lasso... ("+str(int((iteraciones/it_totales)*100))+"%)")
                model = Lasso(alpha=p1)
            else:
                print("Estudiando Ridge... ("+str(int((iteraciones/it_totales)*100))+"%)")
                model = Ridge(alpha=p1)
            model.fit(X_train,Y_train)
            predicciones = model.predict(X_test)
            resultados = evaluarModelo(Y_test,predicciones)
            parametros.append([p1])
            metricas.append(resultados)

    return parametros, metricas
