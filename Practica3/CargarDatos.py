from ucimlrepo import fetch_ucirepo 
import pandas as pd

def cargarDatos(data_id):

    dataUCIML = fetch_ucirepo(id=data_id) 

    input = dataUCIML.data.features 
    output = dataUCIML.data.targets 

    targets = output.columns
    dataset = pd.DataFrame(input)

    for target in targets:
        dataset[target] = output[target]
   
    return dataUCIML, dataset