import pandas as pd
from sklearn.calibration import LabelEncoder
from sklearn.discriminant_analysis import StandardScaler
from .tratamientoAusentes import tratamientoAusentes
from Utilidades import *
from .Opciones import *

def preprocesamientoDatos(dataset,mostrar_en_terminal,generar_ficheros):

    #Solución de los valores ausentes.
    '''
    - Si el número de valores anómalos es altísimo, se elimina el atributo ya que, si se rellenaran,
    serían todos iguales.
    - Si es un valor no es numérico, se usa la moda.
    - Si el valor es numérico y tiene un valor muy alto de outliers, se usa la mediana
    - En otro caso, se usa la media.
    '''
    tratamientoAusentes(dataset)

    #Conversión de variables categóricas en numéricas
    #Se trata a 'day_of_week' y 'month' como categóricos a pesa de ser tipo Date debido a
    #su enfoque clasificatorio y que sus valores no cambian a diferencia de variables numéricas como age, que incrementa
    #con el tiempo.
    categoricos = ['job','marital','education','contact','month']
    dataset = pd.get_dummies(dataset,columns=categoricos)

    #Conversión de variables binarias a numéricas.
    binarias = ['default','housing','loan','y','job_admin.', 'job_blue-collar', 'job_entrepreneur', 'job_housemaid', 'job_management', 
                'job_retired', 'job_self-employed', 'job_services', 'job_student', 'job_technician','job_unemployed', 'marital_divorced',
                'marital_married', 'marital_single', 'education_primary', 'education_secondary', 'education_tertiary', 'contact_cellular', 
                'contact_telephone','month_apr', 'month_aug', 'month_dec', 'month_feb', 'month_jan', 'month_jul', 'month_jun', 'month_mar',
                'month_may', 'month_nov', 'month_oct', 'month_sep']

    encoder = LabelEncoder()
    for atr in binarias:
        dataset[atr] = encoder.fit_transform(dataset[atr])

    #Estandarización de las variables numéricas
    estandarizador = StandardScaler()

    #No queremos estandarizar la variable de salida.
    salida = dataset['y']
    dataset.drop('y',axis=1,inplace=True)
    #Aplico la transformación
    estandarizador.fit(dataset)
    atr_estandarizados = estandarizador.transform(dataset)
    #Creo un nuevo dataset estandarizado
    dataset_standard = pd.DataFrame(atr_estandarizados,columns=dataset.columns)
    dataset['y'] = salida
    dataset_standard['y'] = salida

    resultado(p3_exit,"preprocesamiento_datos.txt",dataset_standard,mostrar_en_terminal,generar_ficheros)
    if generar_ficheros: dataset_standard.to_csv(preprocessed_exit,index=False)

    return dataset_standard