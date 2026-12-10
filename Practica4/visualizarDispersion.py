from matplotlib import pyplot as plt
from .Config import *
from .resultadoFigura import resultadoFigura

def visualizarDispersion(data,hist,terminal,fichero,prefijo):

    #Recorro todos los atributos del dataset y genero un gráfico por cada uno.
    #Si hist es True se dibuja el histograma y, en otro caso, el diagrama de cajas.
    #El prefijo sirve para distinguir los ficheros según el dataset que se está visualizando
    #(por ejemplo, los atributos originales y los residuos) y que no se sobrescriban.
    atributos = list(data.columns)
    for atr in atributos:
        if(hist):
            plt.hist(data[atr],edgecolor = 'black')
            plt.title('Histograma de ' + atr)
            resultadoFigura(figures_exit,prefijo + "histograma_" + atr + ".png",terminal,fichero)
        else:
            plt.boxplot(data[atr], vert = False)
            plt.title('Diagrama de cajas de ' + atr)
            resultadoFigura(figures_exit,prefijo + "cajas_" + atr + ".png",terminal,fichero)
