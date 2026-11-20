from Array import array
from Dibujos import escoger_Dibujo
import Dibujos

class ahorcado:

    def __init__(self, word : str, clue: str, special : bool, diff : str) -> None:
        self.__palabra = word
        self.__pista = clue
        self.__catEspecial = special
        self.__dificultad = diff

# Metodos GET
    def get_Palabra(self) -> str :
        return self.__palabra

    def get_Pista(self) -> str :
        return self.__pista

    def get_Especial(self) -> bool :
        return self.__catEspecial

    def get_Dificultad(self) -> str :
        return self.__dificultad

# Metodos SET
    def set_Palabra(self, x : str) -> None:
        self.__palabra = x
    
    def set_Pista(self, x : str) -> None:
        self.__pista = x

    def set_Especial(self, x : bool) -> None:
        self.__catEspecial = x
   
    def set_Dificultad(self, x : str) -> None:
        self.__dificultad = x

# Funcion para jugar

    def jugar(self) -> None:
        
        CORRECTO = "\033[92m"
        INCORRECTO = "\033[91m"
        RESET = "\033[0m"

        dibujo = Dibujos.escoger_Dibujo(self.__catEspecial)
        intentos = len(dibujo)
        strikes = 0
        victory = False
        largo_Palabra = len(self.__palabra)

        # Creacion de los arreglos
        # MASTER: es el arreglo de la palabra compelta
        # USER: es donde se muestran las letras que el usuario ya lleno
        # LETTR: lista que guarda que letras ya han sido usadas
        # WORDZ: lista de palabras usadas
        master = array(largo_Palabra)
        for i in range(largo_Palabra):
            master[i] = self.__palabra[i]

        user = array(largo_Palabra)
        for j in range(largo_Palabra):
            user[j] = "_"

        lettr = list()
        wordz = list()
        #iterador = 0
        while strikes < intentos and victory == False :
            match = False
            print(f"=============Ahorcado categoria {self.__dificultad}==============\n    TIENES {strikes} STRIKES")
            # DEBUG
            #iterador = iterador + 1 
            #print(f"<<<DEBUG>>>\nIntentos {intentos} |Vicoria {victory} |Ciclos {iterador} |Palabra {self.__palabra} |Etapa del dibujo{strikes}")

            print(dibujo[strikes])
            #print(master.__str__())
            print(user.__str__())
            if lettr:
                print("LETRAS EVALUADAS")
                print(" ".join(lettr))
            if wordz:
                print("PALABRAS EVALUADAS")
                print("".join(wordz))
            if strikes >= 3:
                print(f"\n  PISTA: {self.__pista}\n")
            letra = input("Ingresar una letra u oracion (si es una oracion se evalua toda la oración no letra por letra)\n  ->").strip()
            # Verifica si el usuario no ingreso nada
            if not letra:
                print("No se detecto ningun input. Ingresar letra u oracion")
            
            # Verifica si el usuario ingreso una sola letra
            elif len(letra) == 1:
                for l in range(largo_Palabra):
                    if letra == master[l]:
                        match = True
                        user[l] = letra
                        if not any(letra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "") for elemento in lettr): 
                            lettr.append(f"{CORRECTO}{letra}{RESET}")
                        if all(user[i] == master[i] for i in range(largo_Palabra)):
                        #if user == master:
                            victory = True
                if match == False:
                    if not any(letra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "") for elemento in lettr):
                        lettr.append(f"{INCORRECTO}{letra}{RESET}")
                        strikes=strikes+1
           # Si se llega a este punto se considera que la variable letra fue una oracion 
            else:
                if letra == self.__palabra:
                    victory = True
                else:
                    if not any(letra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "").strip() for elemento in wordz):
                        wordz.append(f"{INCORRECTO}{letra}{RESET} ")
                        strikes = strikes + 1

        if victory == True:
            print(f"\nFELICIDADES GANASTE\nAdivinaste la palbra {self.__palabra}\n\n")
        else:
            print(f"\nMEJOR SUERTE LA PROXIMA\nTu palabra era { self.__palabra}\n\n")
