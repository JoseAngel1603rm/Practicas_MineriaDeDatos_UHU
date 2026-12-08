from ucimlrepo import fetch_ucirepo 


def cargarDatos(dataset_id):

    heart_disease = fetch_ucirepo(id=dataset_id) 

    input = heart_disease.data.features #Obtención de características/variables de entrada del dataset.
    output = heart_disease.data.targets #Obtención de las variables objetivos o salidas del dataset.

    targets = output.columns #Accediendo al atributo "columns", obtengo el NOMBRE de las variables de salida.
    
    #Creación del dataset completo. Se partió de las entradas y luego se añadieron las salidas para formarlo.
    dataset = input
    for target in targets:
        dataset[target] = output[target]

    return dataset, input, output