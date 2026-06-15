class CuentaBancaria:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def mostrar_saldo(self):
        print(f"\n===== B A N C O  E S T A D O ===== \n   Titular: {self.titular} \n   Saldo: ${self.saldo} \n")

    def depositar(self, cantidad):
        self.saldo += cantidad
        print(f"Deposito realizado correctamente... \nSe deposito: {cantidad} \n")

    def retirar(self, cantidad):
        self.saldo -= cantidad
        print(f"Retiro realizado correctamente... \nSe retiro: {cantidad} \n")

try:
    nombre_titular = input("Nombre Completo: ")

    t = CuentaBancaria(nombre_titular)

    while True:
        print("\n¿Que desea hacer? \n1. Ver saldo \n2. Depositar \n3. Retirar \n4. Salir \n")
        opcion = int(input(" : "))

        if opcion in [1, 2, 3, 4]:
            if opcion == 1:
                t.mostrar_saldo()

            elif opcion == 2:
                t.depositar()

            elif opcion == 3:
                t.retirar()

            else:
                print("¡Vuelva pronto! \nSaliendo...")
                break
        
        else:
            print("Opción invalida: El digito que ingreso no esta en el rango. \n")

except ValueError:
    print("Error: El valor que ingreso no corresponde con el tipo requerido. \n")