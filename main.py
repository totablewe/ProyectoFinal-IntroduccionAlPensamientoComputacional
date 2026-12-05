from Hangman import ahorcado
import json
import random

def obtener_palabras(level) -> tuple[str,str]:
    with open(f"niveles/{level}.json", "r", encoding= "utf-8") as file:
        data = json.load(file)
    seleccion = random.choice(data["words"])
    return seleccion["word"], seleccion["clue"]

def usuario_ingresado(tablero : list, nombre : str, puntos : int) -> bool:
    if not tablero:
        return False
    else:
        for registros in tablero:
            if registros["Nombre"] == nombre:
                registros["Puntos"] = registros["Puntos"]+puntos
                return True
    return False

def sort_dict(lista : list) -> None:
    n = len(lista)
    for i in range(n-1):
        elemento = lista[i]
        puntos = elemento["Puntos"]
        max_index = i
        for j in range(i+1, n):
            tmpelemento = lista[j]
            comppuntos = tmpelemento["Puntos"]
            if comppuntos > puntos:
                max_index = j
        lista[i], lista[max_index] = lista[max_index], lista[i]

def print_tablero(lista : list)->None:
    print(f"{'NOMBRE':<15} {'PUNTOS':<10}")
    for elemento in lista:
        print(f"{elemento["Nombre"]:<15} {elemento["Puntos"]:<10}")

def precargar_tablero(lista : list, bandera : bool) -> None:
    if bandera == True:
        nombre = ["Italia", "Ali", "Daniel"]  
        for i in range(3):
            registro = {"Nombre" : nombre[i], 
                        "Puntos" : random.randint(10,70)}
            lista.append(registro)



def main():
    puntuaciones = list()
    registro = dict()
    precargar_tablero(puntuaciones, True)
    while True:
        especial = False
        palabra = None
        pista = None
        dificultad = None
        ready = False

        opc = input("==========AHORCADO==========\nSelecciona una dificultad o presiona x para salir\n  1)Fácil  2)Media  3)Difícil  4)Ver tablero  5)Ordenar tablero\n\n->").lower()
        match opc:
            
            case "1" | "facil" | "fácil":
                palabra, pista = obtener_palabras("ez")
                dificultad = "FACIL"
                ready = True
            
            case "2" | "medio" | "moderado" | "mediana" | "mediano":
                palabra, pista = obtener_palabras("mdm")
                dificultad = "MEDIA"
                ready = True
            
            case "3" | "dificil" | "difícil":
                palabra, pista = obtener_palabras("hrd")
                dificultad = "DIFICIL"
                ready = True

            case "4" | "Tablero" | "puntuaciones":
                print("\n=============================")
                if not puntuaciones:
                    print("Cuánto vacío ...\nNingún puntaje registrado hasta el momento")
                else:
                    print("TABLERO")
                    print_tablero(puntuaciones)
                print("=============================\n")
            
            case "5" | "Ordenar":
                print("\n=============================")
                if not puntuaciones or len(puntuaciones) == 1:
                    print("No hay nada que ordenar")
                else:
                    sort_dict(puntuaciones)
                    print("Los puntajes han sido ordenados")
                print("=============================\n")
            
            case "86" | "secret" | "secreto":
                palabra, pista = obtener_palabras("secret")
                dificultad = "ESPECIAL"
                especial = True
                ready = True
            
            case "x" | ":q":
                print("\n=============================")
                print("Saliendo\n")
                if not puntuaciones:
                    print("No se registraron puntajes antes de salir")
                else:
                    print("Puntuaciones finales")
                    sort_dict(puntuaciones)
                    print_tablero(puntuaciones)
                print("=============================\n")
                break

            case _:
                print("Opcion inválida")

        #ahorcado(palabra, pista, especial, dificultad)
        if ready == True:
            play = ahorcado(palabra, pista, especial, dificultad)
            nombre, puntos = play.jugar()
            if usuario_ingresado(puntuaciones, nombre, puntos) == False:
                registro = {"Nombre" : nombre, 
                            "Puntos" : puntos}
                puntuaciones.append(registro)

if __name__ == "__main__":
    main()
