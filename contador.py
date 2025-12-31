# Programa para contar palabras en un archivo de texto
import re


class ContadorDePalabras:
    def __init__(self):
        self.texto = ""

    def leer_archivo(self, ruta):
        """Lee el contenido de un archivo de texto."""
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                self.texto = archivo.read()
        except FileNotFoundError:
            print("El archivo no existe. Verifique la ruta e intente nuevamente.")
            raise

    def contar_palabras(self):
        """Cuenta las palabras en el texto y devuelve el total y la frecuencia."""
        # Separar el contenido en palabras
        palabras = re.findall(r"\b\w+\b", self.texto.lower())
        # Contar las palabras
        contador = len(palabras)
        # Contar frecuencia de palabras
        frecuencia = {}
        for palabra in palabras:
            frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
        return contador, frecuencia


# Programa principal
if __name__ == "__main__":
    contador = ContadorDePalabras()
    ruta = input("Ingrese la ruta del archivo de texto: ")
    contador.leer_archivo(ruta)
    total, frecuencia = contador.contar_palabras()
    print(f"El archivo de texto tiene {total} palabras.")
    print(frecuencia)
