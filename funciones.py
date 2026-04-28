

def menu():
    print("#####Calculadora#####")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Resto")
    print("6. Potencia")
    print("7. Salir")    

def calcular(num1,num2,opcion):
    if opcion == 1:
        print("Sumando")
        return num1+num2
    elif opcion == 2:
        print("Restando")  
        return num1 - num2       
    elif opcion == 3:
        print("Multiplicando")        
        return num1 * num2        
    elif opcion == 4:
        print("Dividiendo")
        while num2 == 0:
            print("No se puede dividir por cero: ")
            num2 = int(input("Ingrese el segundo digito nuevamente: "))
        return num1 // num2        
    elif opcion == 5:
        print("Resto de la division")        
        return num1 % num2
    elif opcion == 6:
        print("Potencia")
        return num1 ** num2
    else:
        print("Opcion no valida, intente nuevamente")