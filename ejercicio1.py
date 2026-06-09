
medico_especialista = 0
medico_residente = 0

print("---Registro medicos---")

while True:
    try:
        cantidad_resgistro = int(input("¿Cauntos médicos desea registrar?"))
        if cantidad_resgistro <= 0:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
        else:
            break
    except:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

for i in range(cantidad_resgistro):

    while True:
        nombre = input("Nombre Profesional: ")
        if len(nombre) >= 6 and " " not in nombre:
            break
        else:
            print("El nombre debe tener al menos 6 caracteres y no contener espacios.")

    while True:
        try:
            exp = int(input("Años de experiencia: "))
            if exp <= 0:
                print ("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
            else:
                break
        except:
            print ("¡Error clínico! Ingresa un número entero positivo para la experiencia.")

    if exp > 5:
        medico_especialista += 1
    else:
        medico_residente += 1

print(f"¡El hospital cuenta con {medico_especialista} Especialistas Senior y {medico_residente} Residentes Junior!")



