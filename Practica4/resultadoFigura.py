from matplotlib import pyplot as plt

def resultadoFigura(carpeta,nombre,mostrar,generar):

    #Guardo la figura antes de mostrarla porque, al cerrar la ventana de plt.show(),
    #la figura se vacía y el fichero se guardaría en blanco.
    if generar: plt.savefig(carpeta + "/" + nombre)
    if mostrar: plt.show()

    #Cierro la figura para que no se acumulen en memoria al generar muchas seguidas.
    plt.close()
