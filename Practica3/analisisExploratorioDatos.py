from .hallarValoresAusentes import hallarValoresAusentes
from .detectarOutliers import detectarOutliers
from .Opciones import *
from Utilidades import *


def analisisExploratorioDatos(dataUCML,dataset,terminal,fichero):

    obj = dataset['y']
    if terminal: print("Variable objetivo: " + str(obj))

    vars = dataUCML.variables
    if terminal: print("\nVariables de entrada: " + str(vars))

    stats = dataset.describe()
    if terminal: print("\nEstadísticas descriptivas del dataset:\n" + str(stats))

    num_ausentes, pos_ausentes = hallarValoresAusentes(dataset)
    if terminal: 
        print("\nValores ausentes:\n" + str(num_ausentes))
        print("\nPosiciones de los valores ausentes:\n" + str(pos_ausentes))

    #Valores anómalos, inconvenientes pero no erróneos.
    total_outliers, posiciones_outliers = detectarOutliers(dataset)
    if terminal:
        print("\nNúmero de valores anómalos por columna:\n" + str(total_outliers))
        print("\nPosiciones de los valores anómalos:\n" + str(posiciones_outliers))


    if fichero:
        escritura = "Variable objetivo: " + str(obj) + "\n\n"
        escritura += "Variables de entrada: " + str(vars) + "\n\n"
        escritura += "Estadísticas descriptivas del dataset:\n" + str(stats) + "\n\n"
        escritura += "Valores ausentes:\n" + str(num_ausentes) + "\n\n"
        escritura += "Posiciones de los valores ausentes:\n" + str(pos_ausentes) + "\n\n"
        escritura += "Número de valores anómalos por columna:\n" + str(total_outliers) + "\n\n"
        escritura += "Posiciones de los valores anómalos:\n" + str(posiciones_outliers) + "\n\n"
        generarFichero(p3_exit, "analisis_exploratorio_datos.txt", escritura)
