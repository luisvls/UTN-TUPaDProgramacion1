# Ejercicio 4

# Asigno las variables iniciales que no dependen de un input
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

# Solicito el nombre del agente.
nombre_agente = input("Ingrese nombre del agente: ").strip()

# Valido mediante ciclo while que el nombre solo sea del alfabeto y no esté vacío.
while (
    not nombre_agente.isalpha()
):  # Anteriormente he agregado 'or nombre_agente == ""'. Pero .isalpha() ya lo verifica.
    print("Por favor, ingresa un nombre con letras (sin símbolos) y que no esté vacío.")
    nombre_agente = input("Ingrese nombre del agente: ").strip()

movimiento_anti_spam = 0
bloqueo = False

# Valido que los estados sean los correctos para correr el juego.
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print(f"Tu energía es: 💪 → {energia} ←")
    print(f"Tu tiempo es: ⏳ → {tiempo} ←")
    print(f"Cerraduras abiertas: 🔓 → {cerraduras_abiertas} ←")

    # Menú del juego
    opcion_menu_str = input(
        """
Opción 1: Forzar cerradura 🔐
Opción 2: Hackear panel 💻
Opción 3: Descansar 😴

Seleccionar una opción: 
"""
    ).strip()

    if (
        not opcion_menu_str.isdigit()
    ):  # Condicional para validar que estén ingresando solamente dígitos.
        print("¡Error: se debe ingresar un número entero positivo!")
        continue

    opcion_menu = int(opcion_menu_str)  # Convertimos el valor de string a integer

    if not opcion_menu in (
        1,
        2,
        3,
    ):  # Valido que solamente ingresen valores del 1 al 3.
        print("¡Error: Se debe ingresar un valor del 1 al 3!")
        continue

    # * Opcion 1
    if opcion_menu == 1:  # Completamos los procesos si seleccionaron opción 1.
        movimiento_anti_spam += 1

        if movimiento_anti_spam == 3:
            alarma = True
            energia -= 20
            tiempo -= 2
        else:
            # Riesgo de alarma si energía < 40 - Esta consigna está muy confusa en el enunciado.
            energia -= 20
            tiempo -= 2
            if energia < 40:
                print("👀 Riesgo de alarma")
                riesgo_str = input("Elegí un número entre 1 y 3 🎲: ").strip()

                while not riesgo_str.isdigit() or riesgo_str not in ("1", "2", "3"):
                    print("Error: debe ser un número entre 1 y 3.")
                    riesgo_str = input("Elegí un número entre 1 y 3: ").strip()

                riesgo = int(riesgo_str)
                if riesgo == 3:
                    alarma = True

            # Abrir cerradura si no hay alarma
            if alarma == False:
                cerraduras_abiertas += 1

    # * Opcion 2
    elif opcion_menu == 2:  # Completamos los procesos si seleccionaron opción 2.
        movimiento_anti_spam = 0
        energia -= 10
        tiempo -= 3
        for i in range(4):
            codigo_parcial += "A"
            print(f"💻 Intento {i+1}, código parcial: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1

    # * Opcion 3
    elif opcion_menu == 3:  # Completamos los procesos si seleccionaron opción 3.
        movimiento_anti_spam = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma == True:
            energia -= 10

    # Validación al final de cada vuelta del while.Regla de bloqueo por
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True
        break


# Condicionales por fuera del while. Validaciones finales.
if cerraduras_abiertas == 3:
    print("VICTORIA")
elif energia <= 0 or tiempo <= 0:
    print("💀 DERROTA")
elif bloqueo == True:
    print("DERROTA (bloqueo) 💀")
