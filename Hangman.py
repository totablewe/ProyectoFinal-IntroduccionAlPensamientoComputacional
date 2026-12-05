from Array import array
from Dibujos import escoger_dibujo


class ahorcado:

# Metodo constructor
    def __init__(self, word : str, clue: str, special : bool, diff : str) -> None:
        self.__palabra = word
        self.__pista = clue
        self.__catEspecial = special
        self.__dificultad = diff

# Metodos GET
    def get_palabra(self) -> str :
        return self.__palabra

    def get_pista(self) -> str :
        return self.__pista

    def get_especial(self) -> bool :
        return self.__catEspecial

    def get_dificultad(self) -> str :
        return self.__dificultad

# Metodos SET
    def set_palabra(self, x : str) -> None:
        self.__palabra = x
    
    def set_pista(self, x : str) -> None:
        self.__pista = x

    def set_especial(self, x : bool) -> None:
        self.__catEspecial = x
   
    def set_dificultad(self, x : str) -> None:
        self.__dificultad = x

# Funciones para jugar

    def crear_master(self, largo : int) -> array:
        master = array(largo)
        for i in range(largo):
            master[i] = self.__palabra[i]
        return master

    def crear_user(self, largo : int) -> array:
        user = array(largo)
        for i in range(largo):
            user[i] = "_"
        return user

    def dibujar_interfaz(self, dibujo : list, user : array, letras : list, words : list, strikes : int) -> None:
        print(f"=============Ahorcado categoría {self.__dificultad}==============\n    TIENES {strikes} STRIKES")
        print(dibujo[strikes])
        print(user.__str__())
        if letras:
            print("LETRAS EVALUADAS")
            print(" ".join(letras))
        if words:
            print("PALABRAS EVALUADAS")
            print(" ".join(words))
        if strikes >= 3:
            print(f"\n  PISTA: {self.__pista}\n")

    def evaluar_letra(self, CORRECTO : str, INCORRECTO : str, RESET : str, letra : str, largoPalabra : int, master : array, user : array, letras : list, strikes : int, match : bool, victory : bool) -> tuple [int, bool]:
        for i in range(largoPalabra):
            if letra == master[i]:
                match = True
                user[i] = letra
                if not any(letra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "") for elemento in letras):
                    letras.append(f"{CORRECTO}{letra}{RESET}")
                if all(user[j] == master[j] for j in range(largoPalabra)):
                    victory = True
                    break
        if match == False:
            if not any(letra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "") for elemento in letras):
                letras.append(f"{INCORRECTO}{letra}{RESET}")
                strikes = strikes + 1
        return strikes, victory
 
    def evaluar_palabra(self, CORRECTO : str, INCORRECTO : str, RESET : str, palabra : str, palabras : list, strikes : int, victory : bool) -> tuple [int, bool]:
        if palabra == self.__palabra:
            victory = True
        else:
            if not any(palabra == elemento.replace(CORRECTO, "").replace(RESET, "").replace(INCORRECTO, "") for elemento in palabras):
                palabras.append(f"{INCORRECTO}{palabra}{RESET}")                    
                strikes = strikes + 1
        return strikes, victory

    def asignar_puntos(self, strikes : int, dificultad : str) -> int: 
        puntos = 0
        if dificultad == "FACIL":
            puntos =puntos + 10
        elif dificultad == "MEDIA":
            puntos =puntos + 20
        else:
            puntos =puntos + 40

        if strikes == 0:
            puntos = puntos + 15
        elif strikes < 3:
            puntos = puntos + 5 
        return puntos
        

    def jugar(self) -> tuple[str, int]: 
        CORRECTO = "\033[92m"
        INCORRECTO = "\033[91m"
        RESET = "\033[0m" 
        
        dibujo = escoger_dibujo(self.__catEspecial)
        intentos = len(dibujo)
        strikes = 0
        victory = False
        largo_Palabra = len(self.__palabra)

        # Creacion de los arreglos
        # MASTER: es el arreglo de la palabra compelta
        # USER: es donde se muestran las letras que el usuario ya lleno
        # LETTR: lista que guarda que letras ya han sido usadas
        # WORDZ: lista de palabras usadas
        master = self.crear_master(largo_Palabra)
        user = self.crear_user(largo_Palabra)
        lettr = list()
        wordz = list()
        while strikes < intentos and victory == False :
            match = False
            self.dibujar_interfaz(dibujo, user, lettr, wordz, strikes)
            letra = input("Ingresar una letra u oración (si es una oración, se evalua toda la oración no letra por letra)\n  ->").lower().strip()
            
            # Verifica si el usuario no ingreso nada
            if not letra:
                print("No se detectó ningún input. Ingresar letra u oración")
            
            # Verifica si el usuario ingreso una sola letra
            elif len(letra) == 1:
                strikes, victory = self.evaluar_letra(CORRECTO, INCORRECTO, RESET, letra, largo_Palabra, master, user, lettr, strikes, match, victory)
           
            # Si se llega a este punto se considera que la variable letra fue una oracion 
            else:
                strikes, victory = self.evaluar_palabra(CORRECTO, INCORRECTO, RESET, letra, wordz, strikes, victory)

        if victory == True:
            puntos = self.asignar_puntos(strikes, self.__dificultad)
            print(f"\nFELICIDADES GANASTE\nAdivinaste la palabra {self.__palabra} ganaste {puntos} puntos\n\n")
        else:
            print(f"\nMEJOR SUERTE LA PRÓXIMA\nTu palabra era { self.__palabra} ganaste 0 puntos\n\n")
            puntos = 0

        
        nombre = input("Ingresa el nombre de usuario a quien se le atribuirán los puntos (case & space sensitive) \n->")
        while not nombre:
            nombre = input("Este campo no puede quedar vacío\nIngresa el nombre de usuario a quién se le atribuirán los puntos\n->")
        
        return nombre, puntos
        
