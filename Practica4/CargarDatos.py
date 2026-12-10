from ucimlrepo import fetch_ucirepo 
import pandas as pd

def cargarDatos(data_id):

    #Descargo el dataset del repositorio de la UCI a partir de su identificador.
    dataUCIML = fetch_ucirepo(id=data_id) 

    input = dataUCIML.data.features 
    output = dataUCIML.data.targets 

    #Uno las variables de entrada y las de salida en un único dataset.
    targets = output.columns
    dataset = pd.DataFrame(input)

    for target in targets:
        dataset[target] = output[target]
   
    return dataset
