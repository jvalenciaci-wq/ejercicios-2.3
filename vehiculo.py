class Vehiculo:
    def __init__(self, velocidad_actual=0):
        self.velocidad_actual = velocidad_actual

    def acelerar(self, incremento):
        self.velocidad_actual += incremento

    def desacelerar(self, decremento_velocidad):
        # La velocidad no puede ser negativa
        if (self.velocidad_actual - decremento_velocidad) < 0:
            self.velocidad_actual = 0
        else:
            self.velocidad_actual -= decremento_velocidad

    def mostrar_velocidad(self):
        print("Velocidad actual:", self.velocidad_actual, "km/h")


if __name__ == "__main__":

    velocidad_inicial = int(input("Ingrese la velocidad inicial: "))
    vehiculo = Vehiculo(velocidad_inicial)

    while True:
        print("\n1. Acelerar")
        print("2. Desacelerar")
        print("3. Mostrar velocidad")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inc = int(input("¿Cuánto desea acelerar?: "))
            vehiculo.acelerar(inc)

        elif opcion == "2":
            dec = int(input("¿Cuánto desea desacelerar?: "))
            vehiculo.desacelerar(dec)

        elif opcion == "3":
            vehiculo.mostrar_velocidad()

        elif opcion == "4":
            print("Programa finalizado")
            break

        else:
            print("Opción inválida, intente de nuevo")
