from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

def evaluarModelo(Y_test, predicciones):

    #Calculo las métricas de regresión comparando los valores reales con las predicciones.
    #RMSE -> Raíz del MSE, para tener el error en las mismas unidades que la variable de salida.
    mse = mean_squared_error(Y_test,predicciones)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(Y_test,predicciones)
    r2 = r2_score(Y_test, predicciones)

    return [mse,rmse,mae,r2]
