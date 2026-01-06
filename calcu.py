# hacemos un ciclo while para que se repita el programa a menos que el usuario escoja la opción 5
continuar = True
while continuar == True:
    # le damos la bienvenida al usuario
    print("¡Bienvenido a mi calculadora!")
    # le pedimos al usuario que ingrese 2 números para hacer la operación
    num1 = float(input("Ingresa tu primer número: "))
    num2 = float(input("Ingresa tu segundo número: "))
    # le repetimos al usuario sus números
    print(f"tus números son {num1} y {num2}")
    # le pedimos al usuario que escoja una opción a hacer en la calculadora
    print("\nEscoge una operación que hacer: ")
    print("1. suma: ")
    print("2. resta: ")
    print("3. multiplicación: ")
    print("4. división: ")
    print("5. salir: ")
    opcion = int(input("Escoge un número entre 1 y 5: "))
    # creamos el menú con las condicionales
    if opcion == 1:
        resultado = num1 + num2
        print(f"El resultado de {num1} + {num2} es {resultado}")
        
    elif opcion == 2:
        resultado = num1 - num2
        print(f"El resultado de {num1} menos {num2} es {resultado}")
        
    elif opcion == 3:
        resultado = num1 * num2
        print(f"El resultado de {num1} por {num2} es {resultado}")
        
    elif opcion == 4:
        resultado = num1 / num2
        print(f"El resultado de {num1} entre {num2} es {resultado}")
        
    elif opcion == 5:
        print("Gracias por usar la calculadora, adiós: ")
        continuar = False
    else:
        print("Ingresa un número válido del 1 al 5: ")