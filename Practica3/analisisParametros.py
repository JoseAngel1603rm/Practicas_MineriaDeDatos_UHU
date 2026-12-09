from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from .Opciones import *
from .evaluarModelo import evaluarModelo


def analizarParametros(par1,par2,par3,input,output,modelo,train_size):

    parametros = list()
    metricas = list()
    semilla = 77

    #Quiero predecir las iteraciones totales para llevar un seguimiento del progreso
    #durante la ejecución en %
    if(modelo != DECISION_TREE):
        it_totales = len(par1)*len(par2)*len(par3)
    else:
        it_totales = len(par1)*len(par2)

    iteraciones = 0
    for p1 in par1:
        for p2 in par2:
            #Si el modelo no es el árbol de decisión, se ejecuta otro for para el tercer parámetro. 
            if(modelo != DECISION_TREE):
                for p3 in par3:
                    iteraciones += 1
                    X_train, X_test, Y_train, Y_test = train_test_split(input, output, train_size=train_size, random_state=semilla)
                    if(modelo == RANDOM_FOREST):
                        print("Estudiando Random Forest... ("+str(int((iteraciones/it_totales)*100))+"%)")
                        model = RandomForestClassifier(max_depth=p1,n_estimators=p2, max_features=p3, random_state=semilla)
                    else:
                        print("Estudiando Gradient Boosting... ("+str(int((iteraciones/it_totales)*100))+"%)")
                        model = GradientBoostingClassifier(max_depth=p1,n_estimators=p2, max_features=p3, random_state=semilla)
                    model.fit(X_train,Y_train)
                    predicciones = model.predict(X_test)
                    resultados = evaluarModelo(X_test,Y_test,predicciones,model)
                    parametros.append([p1,p2,p3])
                    metricas.append(resultados)
            else:
                iteraciones += 1
                X_train, X_test, Y_train, Y_test = train_test_split(input, output, train_size=train_size, random_state=semilla)
                print("Estudiando Decision Tree... ("+str(int((iteraciones/it_totales)*100))+"%)")
                model = DecisionTreeClassifier(max_depth=p1,criterion=p2, random_state=semilla)
                model.fit(X_train,Y_train)
                predicciones = model.predict(X_test)
                resultados = evaluarModelo(X_test,Y_test,predicciones,model)
                parametros.append([p1,p2])
                metricas.append(resultados)

    return parametros, metricas