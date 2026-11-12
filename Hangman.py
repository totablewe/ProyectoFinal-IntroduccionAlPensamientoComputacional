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
        while strikes < intentos and victory == False :
            print(f"=============Bienvenido a ahorcado categoria {self.__dificultad}==============\n    TIENES {strikes} STRIKES")
            print(dibujo[strikes])
            strikes=strikes+1
        if victory == True:
            print(f"\n\nFELICIDADES GANASTE")
        else:
            print(f"\n\nMEJOR SUERTE LA PROXIMA\nTu palabra era {self.__palabra}")

        

