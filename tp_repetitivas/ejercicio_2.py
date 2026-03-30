# * Ejercicio 2

# Credenciales fijas
usuario_valido = "alumno"
clave_valida = "python123"

intentos = 0
acceso = False

#! Validar un máximo de 3 intentos de inicio de sesión
while intentos < 3:
    usuario = input("Ingresar usuario: ")
    clave = input("Ingresar clave: ")

    if usuario == usuario_valido and clave == clave_valida:
        acceso = True
        break  # Damos acceso y salimos del while.
    else:
        print("¡Error: usuario y clave incorrectos!")
        intentos += 1  # Caso contrario, sumamos de a 1 en la variable intentos.

#! Bloqueo de cuenta
if not acceso:
    print("Cuenta bloqueada.")
else:
    # Menu de opciones
    while True:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion_str = input(
            "Opción: "
        ).strip()  # Con .strip() eliminamos cualquier espacio antes del número (elección) o después.

        # Validamos si es número
        if (
            not opcion_str.isdigit()
        ):  # .isdigit nos devuelve True si solamente contiene dígitos, en caso de que ingresen cualquier otro valor da False.
            print("Error, debe ingresar un valor numérico.")
            continue  # Sí el usuario ingreso un número positivo saltamos al siguiente paso.

        opcion = int(opcion_str)  # Pasamos de valor string a integer

        # Validamos las opciones seleccionadas
        if not opcion in (1, 2, 3, 4):
            print("Error: debes ingresar un valor entre 1 a 4.")
        else:
            # Validamos las opciones seleccionadas
            if opcion == 1:
                print("Inscripto")
            elif (
                opcion == 2
            ):  # Debemos solicitar nueva clave con un mínimo de 6 caracteres.
                nueva_clave = input(
                    "Por favor, ingresar nueva clave (mínimo 6 caracteres): "
                ).strip()
                if len(nueva_clave) < 6:
                    print("Error: la clave debe tener un mínimo de 6 caracteres.")
                    continue

                confirmacion = input(
                    "Confirmar nueva clave: "
                )  # Pedido de confirmación para la nueva clave, deben coincidir.

                # Validamos que sean iguales con if
                if nueva_clave != confirmacion:
                    print("Error, las claves no coinciden")
                    continue

                # Clave confirmada
                clave_valida = nueva_clave
                print("Clave cambiada con éxito")
            elif opcion == 3:  # Mensaje motivacional
                print(
                    "¡Sigue practicando con Python, por más que cueste, la práctica hace al maestro!"
                )
            else:  # opción 4
                print("Saliendo del programa...")
                break
