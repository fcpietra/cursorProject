# Programa para una calculadora simple
# Pide al usuario una operación y dos números
# Realiza la operación y muestra el resultado

class CalculadoraSimple:
    def __init__(self):
        self.operacion = ""
        self.numero1 = 0
        self.numero2 = 0

    def pedir_operacion(self):
        self.operacion = input("Ingrese la operación: ")
        return self.operacion

    def pedir_numeros(self):
        self.numero1 = float(input("Ingrese el primer número: "))
        self.numero2 = float(input("Ingrese el segundo número: "))
        return self.numero1, self.numero2

    def realizar_operacion(self):
        if self.operacion == "suma":
            return self.numero1 + self.numero2
        elif self.operacion == "resta":
            return self.numero1 - self.numero2
        elif self.operacion == "multiplicacion":
            return self.numero1 * self.numero2
        elif self.operacion == "division":
            return self.numero1 / self.numero2
        else:
            return "Operación no válida"

# Programa principal
if __name__ == "__main__":
    calculadora = CalculadoraSimple()
    calculadora.pedir_operacion()
    calculadora.pedir_numeros()
    resultado = calculadora.realizar_operacion()
    print(f"El resultado de la operación es: {resultado}")
    while True:
        operacion = input("Ingrese la operación: ")  # Pide la nueva operación
        if operacion == "salir":
            break
        calculadora.pedir_numeros()  # Pide los números para la nueva operación
        resultado = calculadora.realizar_operacion()
        print(f"El resultado de la operación es: {resultado}")
