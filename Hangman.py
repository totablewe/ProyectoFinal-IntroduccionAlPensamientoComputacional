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
        dibujo = Dibujos.escoger_Dibujo(self.__catEspecial)
        intentos = len(dibujo)
        strikes = 0
        victory = False
        largo_Palabra = len(self.__palabra)

        #Creacion de los arreglos
        #MASTER: es el arreglo de la palabra compelta
        #USER: es donde se muestran las letras que el usuario ya lleno
        #LETTR: el arreglo que guarda que letras ya han sido usadas
        master = array(largo_Palabra)
        for i in range(largo_Palabra):
            master[i] = self.__palabra[i]

        user = array(largo_Palabra)
        for j in range(largo_Palabra):
            user[j] = "_"

        
        while strikes < intentos and victory == False :
            match = False
            print(f"=============Ahorcado categoria {self.__dificultad}==============\n    TIENES {strikes} STRIKES")
            print(dibujo[strikes])
            #print(master.__str__())
            print(user.__str__())
            if strikes >= 3:
                print(f"   \n\nPISTA: {self.__pista}\n\n")
            letra = input("Ingresar una letra u oracion (si es una oracion se evalua toda la oración no letra por letra)\n  ->")

            if letra == None:
                print("Ingresar letra u oracion")
            elif len(letra) == 1:
                for l in range(largo_Palabra):
                    if letra == master[l]:
                        match = True
                        user[l] = letra
                if match == False:
                    strikes=strikes+1
            else:
                user = master

            if user == master:
                victory = True

        if victory == True:
            print("Ganaste", self.__palabra)
        else:
            print("Perdiste", self.__palabra)





            strikes=strikes+1
        









        if victory == True:
            print(f"\n\nFELICIDADES GANASTE")
        else:
            print(f"\n\nMEJOR SUERTE LA PROXIMA\nTu palabra era {self.__palabra}")

        

