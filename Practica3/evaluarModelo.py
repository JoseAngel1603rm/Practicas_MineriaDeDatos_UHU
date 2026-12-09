from sklearn.metrics import precision_score, roc_curve
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import roc_auc_score
import numpy as np

def evaluarModelo(X_test, Y_test, predicciones, modelo):

    #pos_label=1.0 -> Definicion de cuál es el valor positivo
    #zero_division=1 -> Si hay una division entre 0, forzar que el resultado sea 0
    #average='weighted' -> Parámetro para tratar con clases desvalanceadas
    precision = precision_score(Y_test,predicciones,pos_label=1.0,average='weighted',zero_division=0)
    recall = recall_score(Y_test,predicciones,pos_label=1.0,average='weighted')
    f1 = f1_score(Y_test,predicciones,pos_label=1.0,average='weighted')

    #modelo.predict_proba -> Probabilidad de pertenencia a cada clase para cada muestra en el conjunto de prueba, se coje la segunda columna
    #ya que contiene la probabilidad de que cada muestra pertenezca a la clase positiva.
    conf_mtrx = confusion_matrix(Y_test,predicciones)
    fpr, tpr, t = roc_curve(Y_test, modelo.predict_proba(X_test)[:, 1])
    auc_area = roc_auc_score(Y_test, modelo.predict_proba(X_test)[:, 1])

    return [float(precision),float(recall),float(f1),np.array(fpr),np.array(tpr),float(auc_area),conf_mtrx]