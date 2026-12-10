import numpy as np
from sklearn.discriminant_analysis import StandardScaler
from .visualizarDispersion import visualizarDispersion
from .resultadoFigura import resultadoFigura
from matplotlib import pyplot as plt
import seaborn as sns
from .Config import *
from Utilidades import *

def analisisExploratorioDatos(dataset,terminal,fichero):

    #=======================Información básica=======================#

    #Obtengo las 5 primeras filas, las estadísticas básicas y el número de valores nulos en cada atributo.
    primeras = dataset.head()
    if terminal: print("Primeras 5 filas del dataset:\n" + str(primeras))

    stats = dataset.describe()
    if terminal: print("\nEstadísticas básicas del dataset:\n" + str(stats))

    num_ausentes = dataset.isnull().sum()
    if terminal: print("\nValores ausentes:\n" + str(num_ausentes))

    #=======================Distribución=======================#

    if(histogramas):
        visualizarDispersion(dataset,True,terminal,fichero,"dataset_")

    if(diagrama_cajas):
        #Ningún valor se sitúa fuera de las cajas, no hay outliers.
        visualizarDispersion(dataset,False,terminal,fichero,"dataset_")

    #=======================Correlación=======================#

    correlaciones = None
    if(correlacion):
        #Obtengo la matriz de correlación del dataset
        correlaciones = dataset.corr()
        if terminal: print("\nCorrelación entre variables:\n" + str(correlaciones))

    #=======================Relación características x variable objetivo=======================#

    if(rel_caracteristicas):
        #Visualizo el diagrama de dispersión de cada variable de entrada con el Heating Load
        for atr in dataset.columns[:8]:
            plt.scatter(dataset[atr],dataset['Y1'],edgecolors='black')
            plt.xlabel(atr)
            plt.ylabel("Y1")
            #Líneas base en Y=0 y X=0
            plt.axhline(0, color='black', linewidth=0.8, linestyle='--')
            plt.axvline(0, color='black', linewidth=0.8, linestyle='--')
            resultadoFigura(figures_exit,"dispersion_" + atr + "_Y1.png",terminal,fichero)

    #=======================Variables de superficie=======================#

    if(distr_var_superficie):
        #Genero un gráfico de violín por cada variable de superficie frente a la orientación (X6).
        #Los tres gráficos son iguales salvo en la variable, por lo que los genero con un único bucle.
        variables = ['X5','X3','X4']
        nombres = ['Área de Ventanas','Área de Muros','Área de Techos']

        plt.figure(figsize=(16, 12))
        for i in range(len(variables)):
            plt.subplot(3, 1, i+1)
            sns.violinplot(data=dataset, x='X6', y=variables[i], palette='muted')
            plt.title(nombres[i] + ' (' + variables[i] + ') vs Orientación (X6)')
            plt.xlabel('Orientación (X6)')
            plt.ylabel(nombres[i] + ' (' + variables[i] + ')')

        plt.tight_layout()
        resultadoFigura(figures_exit,"violin_variables_superficie.png",terminal,fichero)

    #=======================Orientación y distribución de ventanas=======================#

    if(ori_distr_sobre_ventanas):
        #Diagrama de cajas del Heating Load (Y1) agrupado por Orientación (X6)
        plt.figure(figsize=(12, 6))
        sns.boxplot(data=dataset, x='X6', y='Y1', palette='muted')
        plt.title('Heating Load (Y1) vs Orientación (X6)')
        plt.xlabel('Orientación (X6)')
        plt.ylabel('Heating Load (Y1)')
        resultadoFigura(figures_exit,"cajas_Y1_orientacion.png",terminal,fichero)

        #Diagrama de cajas del Heating Load (Y1) agrupado por Distribución de ventanas (X7)
        plt.figure(figsize=(12, 6))
        sns.boxplot(data=dataset, x='X7', y='Y1', palette='muted')
        plt.title('Heating Load (Y1) vs Distribución de Ventanas (X7)')
        plt.xlabel('Distribución de Ventanas (X7)')
        plt.ylabel('Heating Load (Y1)')
        resultadoFigura(figures_exit,"cajas_Y1_distribucion_ventanas.png",terminal,fichero)

    #=======================Relaciones no lineales=======================#

    if(transform):
        #Aplico transformaciones logarítmicas, de raíz cuadrada y de estandarización sobre una copia del dataset.
        df_transformed = dataset.copy()

        #Le aplico la transformación a las variables X5, X6, X7 y X8
        #X5 es la variable que menor relación lineal presenta entre las que sí tienen una relación lineal con Heating Load
        variables = ['X5','X6','X7','X8']
        features_transformed = list()
        estandarizador = StandardScaler()

        #Logaritmo de las variables. Sumo 1 para evitar log(0).
        for atr in variables:
            df_transformed['log_' + atr] = np.log(dataset[atr] + 1)
            features_transformed.append('log_' + atr)

        #Raíz cuadrada de las variables
        for atr in variables:
            df_transformed['sqrt_' + atr] = np.sqrt(dataset[atr])
            features_transformed.append('sqrt_' + atr)

        #Estandarización de las variables
        for atr in variables:
            df_transformed['std_' + atr] = estandarizador.fit_transform(dataset[atr].values.reshape(-1,1))
            features_transformed.append('std_' + atr)

        #Genero los gráficos de dispersión de cada transformación frente al Heating Load
        for feature in features_transformed:
            sns.scatterplot(data=df_transformed, x=feature, y='Y1', alpha=0.7, edgecolor=None, color='blue')
            plt.title('Heating Load (Y1) vs ' + feature + ' (Transformada)')
            plt.xlabel(feature)
            plt.ylabel('Heating Load (Y1)')

            #Ajusto los límites de los ejes para que el X empiece en 0 hasta el máximo valor
            plt.xlim(0, df_transformed[feature].max() + 1)
            plt.ylim(dataset['Y1'].min() - 1, dataset['Y1'].max() + 1)
            plt.tight_layout()
            resultadoFigura(figures_exit,"transformada_" + feature + "_Y1.png",terminal,fichero)

    #=======================Fichero de resultados=======================#

    #Acumulo todo el texto obtenido en un único fichero.
    if fichero:
        escritura = "Primeras 5 filas del dataset:\n" + str(primeras) + "\n\n"
        escritura += "Estadísticas básicas del dataset:\n" + str(stats) + "\n\n"
        escritura += "Valores ausentes:\n" + str(num_ausentes) + "\n\n"
        if(correlacion): escritura += "Correlación entre variables:\n" + str(correlaciones) + "\n\n"
        generarFichero(p_exit, "analisis_exploratorio_datos.txt", escritura)
