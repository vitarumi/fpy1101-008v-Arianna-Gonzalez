libros_disponibles = 120
historial_prestamos = 0


print("Bienvenida/o")
print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

while True:
    print("\n===MENÚ PRINCIPAL===")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")

    
    opcion = input("Ingrese una opción (1-5): ")

    if opcion == "1":
        print(f"Quedan {libros_disponibles} libros disponibles.")

    elif opcion == "2":
        while True:
            try:
                libros_prestados = int(input("¿Cuántos libros quieres pedir? "))
                
                if libros_prestados <= 0 or libros_prestados > libros_disponibles:
                    print("Escribe una cantidad válida, no puede ser menor o igual a 0 y no debe superar el stock disponible de libros.")
                else:
                    print(f"Reservaste {libros_prestados} libros.")
                    libros_disponibles -= libros_prestados  
                    historial_prestamos += 1                
                    break
            except:
                print("Escribe una cantidad válida")

    elif opcion == "3":
        while True:
            try:
                libros_a_regresar = int(input("¿Cuántos libros devolverás? "))
                
                if libros_a_regresar <= 0 or (libros_disponibles + libros_a_regresar) > 120:
                    print("Escribe una cantidad válida, la biblioteca no puede superar los 120 libros.")
                else:
                    print(f"Regresaste {libros_a_regresar} libros.")
                    libros_disponibles += libros_a_regresar 
                    historial_prestamos -= 1                
                    break
            except:
                print("Escribe una cantidad válida")

    elif opcion == "4":
        print(f"Hay {historial_prestamos} préstamos activos durante la sesión.")
        
    elif opcion == "5":
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break 
        
    else:
        print("Opción inválida. Por favor, ingrese un número del 1 al 5.")