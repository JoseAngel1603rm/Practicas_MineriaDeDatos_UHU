
def generarFichero(dir, nombre, contenido):
    with open(dir + "/" + nombre, "w") as f:
        f.write(str(contenido))

def resultado(dir, nombre, contenido, terminal, fichero):
    if terminal: 
        print("\n================" + nombre + "================")
        print(contenido)
    if fichero: generarFichero(dir, nombre, contenido)