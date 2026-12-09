mostrar_en_terminal = False
generar_ficheros = True
datasets_100 = True

exit_folder = "Salidas"
p3_exit = "./Practica3/" + exit_folder
preprocessed_exit = p3_exit + "/dataset_preprocesado.csv"
best_params_exit = p3_exit + "/mejores_parametros.csv"
worst_params_exit = p3_exit + "/peores_parametros.csv"
roc_params_exit = p3_exit + "/ParametrosCurvaROC.npz"

hacer_todo = False
hacer_analisis_exploratorio = False
hacer_preprocesado = False
hacer_analisis_parametros = True
mostrar_analisis_parametros = False

generar_barras = True
generar_curva_roc = True

#=================================== CONSTANTES ===================================#

DECISION_TREE = 0
RANDOM_FOREST = 1
GRADIENT_BOOSTING = 2

PAR1 = 0
PAR2 = 1
PAR3 = 2
PRECISION = 0
RECALL = 1
F1 = 2
ROC = 3
CONF_MATRIX = 6