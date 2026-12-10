mostrar_en_terminal = False
generar_ficheros = True
datasets_100 = True

exit_folder = "Salidas"
p_exit = "./Practica4/" + exit_folder
figures_exit = p_exit + "/Figuras"
preprocessed_exit = p_exit + "/dataset_preprocesado.csv"

#=================================== ANÁLISIS EXPLORATORIO ===================================#

histogramas = True
diagrama_cajas = True
correlacion = True
rel_caracteristicas = True
distr_var_superficie = True
ori_distr_sobre_ventanas = True
transform = True

#=================================== ENTRENAMIENTO ===================================#

hiperparametros = True
realesVsPredichos = True
comparacion = True
residuos = True

#=================================== CONSTANTES ===================================#

#Modelos que se pueden estudiar en analizarParametros
DECISION_TREE = 0
RED_NEURONAL = 1
LASSO = 2
RIDGE = 3

#Posiciones de cada métrica en la lista que devuelve evaluarModelo
PAR1 = 0
PAR2 = 1
MSE = 0
RMSE = 1
MAE = 2
R2 = 3
