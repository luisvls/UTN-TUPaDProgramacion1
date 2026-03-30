# Ejercicio 3 - Agenda de turnos con nombres sin listas

# Días de atención, cupos fijos que no incrementan.
lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""


# Solicito nombre del operador
nombre_operador = input("Ingrese su nombre: ").strip()

# Validamos que el nombre sea alpha y no este vacío.
while not nombre_operador.isalpha() or nombre_operador == "":
    print("Error: Ingresar un nombre no vacio y con solamente letras del alfabeto.")
    nombre_operador = input("Ingrese su nombre: ").strip()

# Entramos directo al while indeterminadamente hasta que se elija opción 5 para salir.
while True:
    opcion_str = input(
        """
1. Reservar turno 
2. Cancelar turno (por nombre) 
3. Ver agenda del día 
4. Ver resumen general 
5. Cerrar sistema
"""
    ).strip()

    # Validamos que la opción sea dígito.
    if not opcion_str.isdigit():
        print("Error: debe ingresar un número")
        continue

    opcion = int(opcion_str) #Convertimos a integer, solamente las opciones del menú, no así para los días.

    if opcion < 1 or opcion > 5: # Verificamos rango de 1 a 5.
        print("Error: opción fuera de rango.")

    # *Reservas*
    if opcion == 1:
        # Solicitamos día para turnos
        dia_str = input("Eleigr día (1=Lunes, 2=Martes): ").strip()
        #Validamos si el día es el correcto, excluyendo letras y números que no sean 1 o 2
        if not dia_str.isdigit or dia_str not in ("1", "2"):
            print("Día inválido.")
            continue
        # Nombre del paciente
        nombre = input("Nombre del paciente: ").strip()
        if not nombre.isalpha(): # Verificamos que sea alpha
            print("Nombre inválido.")
            continue

        if dia_str == "1":  # Día lunes
            if nombre in (lunes_1, lunes_2, lunes_3, lunes_4): # iteramos el nombre en los días.
                print("Ese paciente ya tiene turno asignado.")
            elif lunes_1 == "": # Si está vacio, se asigna el nombre en el día.
                lunes_1 = nombre
                print("Turno reservado.")
            elif lunes_2 == "":
                lunes_2 = nombre
            elif lunes_3 == "":
                lunes_3 = nombre
            elif lunes_4 == "":
                lunes_4 = nombre
            else:
                print("No hay turnos disponibles para lunes.")

        else:  # Día martes
            if nombre in (martes_1, martes_2, martes_3):
                print("Ese paciente ya tiene turno asignado")
            elif martes_1 == "":
                martes_1 = nombre
                print("Turno reservado.")
            elif martes_2 == "":
                martes_2 = nombre
                print("Turno reservado.")
            elif martes_3 == "":
                martes_3 = nombre
                print("Turno reservado.")
            else:
                print("No hay turnos disponibles para martes.")

    # Cancelar turnos
    elif opcion == 2:
        dia_str = input("Elegir día (1=Lunes, 2=Martes): ").strip()
        nombre = input("Nombre del paciente: ").strip()

        if dia_str == "1":
            if lunes_1 == nombre:
                lunes_1 = "" # Si el nombre se encuentra en la variable, se reasigna string vacío.
            elif lunes_2 == nombre:
                lunes_2 = ""
            elif lunes_3 == nombre:
                lunes_3 = ""
            elif lunes_4 == nombre:
                lunes_4 = ""
            else:
                print("Paciente no encontrado.") # Caso contrario, paciente no listado.
                continue
            print("Turno cancelado.")

        elif dia_str == "2":
            if martes_1 == nombre:
                martes_1 = ""
            elif martes_2 == nombre:
                martes_2 = ""
            elif martes_3 == nombre:
                martes_3 = ""
            else:
                print("Paciente no encontrado.")
                continue
            print("Turno cancelado.")

    # Agenda del día

    elif opcion == 3:
        dia_str = input("Ver agenda (1=Lunes, 2=Martes): ").strip()

        if dia_str == "1": 
            print("\nAgenda Lunes:")
            print("Turno 1:", lunes_1 if lunes_1 else "(libre)") # Si la variable vale true se imprime nombre paciente, caso contrario se muestra "libre".
            print("Turno 2:", lunes_2 if lunes_2 else "(libre)")
            print("Turno 3:", lunes_3 if lunes_3 else "(libre)")
            print("Turno 4:", lunes_4 if lunes_4 else "(libre)")

        elif dia_str == "2":
            print("\nAgenda Martes:")
            print("Turno 1:", martes_1 if martes_1 else "(libre)")
            print("Turno 2:", martes_2 if martes_2 else "(libre)")
            print("Turno 3:", martes_3 if martes_3 else "(libre)")

        else:
            print("Error: día inválido. Debe ser 1 (Lunes) o 2 (Martes).")

    # Resumen

    elif opcion == 4:
        ocup_lunes = 0 # Acumulador para turnos del lunes y martes respectivamente.
        ocup_martes = 0

        if lunes_1 != "": # Si lunes no está vacío, sumar contador.
            ocup_lunes += 1
        if lunes_2 != "":
            ocup_lunes += 1
        if lunes_3 != "":
            ocup_lunes += 1
        if lunes_4 != "":
            ocup_lunes += 1

        if martes_1 != "":
            ocup_martes += 1
        if martes_2 != "":
            ocup_martes += 1
        if martes_3 != "":
            ocup_martes += 1

        print("\nResumen general:")
        print("Lunes:", ocup_lunes, "ocupados /", 4 - ocup_lunes, "libres") # Se imprime total de acumulador, luego se resta 4 (cantidad máxima de turnos lunes) con el valor del acumulador.
        print("Martes:", ocup_martes, "ocupados /", 3 - ocup_martes, "libres")

        # Se agrega una condición para saber cuál día tiene más turnos.
        if ocup_lunes > ocup_martes:
            print("Día con más turnos: Lunes")
        elif ocup_martes > ocup_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate de turnos.")

    # Salir del programa
    else:
        print("Sistema cerrado.")
        break

# Nota:
# Este ejercicio me llevó hs (7), leer objetivamente el código, borrar todo, empezar nuevamente.
# Sinceramente, uve que ayudarme de material de estudio externo, un poquito de IA (la estructura más que nada), porque no quiero depender de ella para el principio de la carrera , primera vez que la uso en los ejercicios.
# Siendo sincero, este ejercicio no está mal, pero para mí está mal ubicado en el tiempo. Es hasta frustrante de a ratos y no recuerdo-
# -hacer un ejercicio así de largo desde el 2022 que intenté estudiar con Platzi  (JavaScript).
# De todas formas, siento que aprendí cosas, aunque mezcladas pero me gustan los desafíos. Saludos.
