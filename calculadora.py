from funciones2 import menu

menu()
opcion = int(input("Ingrese una opcion: "))

while opcion != 7:
    if opcion == 1:
        print("Sumando")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))

        resultado = num1 + num2

        print(f"El resultado es : {resultado}")
    elif opcion == 2:
        print("Restando")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))

        resultado = num1 - num2

        print(f"El resultado es : {resultado}")
    elif opcion == 3:
        print("Multiplicando")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))

        resultado = num1 * num2

        print(f"El resultado es : {resultado}")
    elif opcion == 4:
        print("Dividiendo")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))

        while num2 == 0:
            print("No se puede dividir por cero!!!")

            num2 = int(input("Corrija esto, vuelva a ingresar el segundo numero: "))

        resultado = num1 // num2

        print(f"El resultado es : {resultado}")
    elif opcion == 5:
        print("Restante de la division")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))

        while num2 == 0:
            print("No se puede dividir por cero!!!")

            num2 = int(input("Corrija esto, vuelva a ingresar el segundo numero: "))

        resultado = num1 % num2

        print(f"El resultado es : {resultado}")        
    elif opcion == 6:
        print("Potencia")

        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))
        
        resultado = num1 ** num2

        print(f"El resultado es : {resultado}")
    else:
        print("Opcion no valida, intente nuevamente")
    menu()

    opcion = int(input("Ingrese una opcion: "))
    