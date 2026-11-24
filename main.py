from Hangman import ahorcado
import json
import random

def obtener_Palabras(level) -> tuple[str,str]:
    with open(f"niveles/{level}.json", "r", encoding= "utf-8") as file:
        data = json.load(file)
    seleccion = random.choice(data["words"])
    return seleccion["word"], seleccion["clue"]

def usuario_Ingresado(tablero : list, nombre : str, puntos : int) -> bool:
    if not tablero:
        return False
    else:
        for registros in tablero:
            if registros["Nombre"] == nombre:
                registros["Puntos"] = registros["Puntos"]+puntos
                return True
    return False




# Plantilla para el sort
def sort(lista : list) -> None:
    n = len(lista)
    for i in range(n-1):
        max_index = i
        for j in range(i+1, n):
            if lista[j] > lista[max_index]:
                max_index = j
        lista[i], lista[max_index] = lista[max_index], lista[i]





def print_Tablero(lista : list)->None:
    print(f"{'NOMBRE':<15} {'PUNTOS':<10}")
    for elemento in lista:
        print(f"{elemento["Nombre"]:<15} {elemento["Puntos"]:<10}")

def main():
    puntuaciones = list()
    registro = dict()
    while True:
        especial = False
        palabra = None
        pista = None
        dificultad = None
        ready = False

        opc = input("==========AHORCADO==========\nSelecciona una dificultad o presiona x para salir\n  0)Como jugar  1)Fácil  2)Media  3)Dificil  4)Ver tablero  5)Ordenar tablero\n\n->").lower()
        match opc:
            
            case "0" | "tutorial":
                print("COMING SOON")
                print("=============================\n\n")

            case "1" | "facil" | "fácil":
                palabra, pista = obtener_Palabras("ez")
                dificultad = "FACIL"
                ready = True
            
            case "2" | "medio" | "moderado" | "mediana" | "mediano":
                palabra, pista = obtener_Palabras("mdm")
                dificultad = "MEDIA"
                ready = True
            
            case "3" | "dificil" | "difícil":
                palabra, pista = obtener_Palabras("hrd")
                dificultad = "DIFICIL"
                ready = True

            case "4" | "Tablero" | "puntuaciones":
                print("TABLERO")
                print_Tablero(puntuaciones)
                print("=============================\n\n")
            
            case "5" | "Ordenar":
                print("AQUI PONDRIA MI ALGORITMO DE ORDENAMIENTO...\n SI TUVIERA UNO")
                print("=============================\n\n")
            
            case "86" | "secret" | "secreto":
                palabra, pista = obtener_Palabras("secret")
                dificultad = "ESPECIAL"
                especial = True
                ready = True
            
            case "x" | ":q":
                break

           # case "\r":
               # print("Opcion invalida 1 ")

            case _:
                print("Opcion invalida")

        #print(palabra,pista)
        #print(palabra, len(palabra))
        
        #ahorcado(palabra, pista, especial, dificultad)
        if ready == True:
            play = ahorcado(palabra, pista, especial, dificultad)
            nombre, puntos = play.jugar()
            #print(f"TABLERO \n{puntuaciones}")
            if usuario_Ingresado(puntuaciones, nombre, puntos) == False:
                registro = {"Nombre" : nombre, 
                            "Puntos" : puntos}
                puntuaciones.append(registro)
               # print(f"Se agrego el registro {registro}\n{usuario_Ingresado(puntuaciones, nombre)}")
                #print(f"Se encontro {nombre} en el tablero\n{usuario_Ingresado(puntuaciones, nombre)}")
            #print("TABLERO")
            #print_Tablero(puntuaciones)


if __name__ == "__main__":
    main()
