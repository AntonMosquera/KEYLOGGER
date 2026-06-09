try:
    with open("mi_archivo.txt", "r") as archivo:
        contenido = archivo.read()
        print(contenido)
except FileNotFoundError:
    print("El archivo no existe.")
except IOError:
    print("Ocurrió un error al leer el archivo.")
