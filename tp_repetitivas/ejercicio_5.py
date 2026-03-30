# Descripción del Escenario

# * Solicito nombre del jugador.
nombre_gladiador = input("Ingresa tu nombre, gladiador: ").strip()

#! While hasta que ingrese un nombre con letras, no vacio.
while not nombre_gladiador.isalpha():
    print("¡Error: Solo se permiten letras!")
    nombre_gladiador = input("Ingresa tu nombre, gladiador: ").strip()
    pass
# Pantalla de bienvenida
print("--- ⚔️  BIENVENIDO A LA ARENA  🤺---")
print("=================================")

# * Estadísticas

# puntos de vida del gladiador
hp_gladiator = 100
# enemigo
hp_enemy = 100
# pociones de vida
hp_potions = 3
# Daño pesado
heavy_damage = 15
# Ataque básico del enemigo
basic_enemy_damage = 12
# Turno del gladiador
turn_gladiator = True


# * Ciclo de combate

#! Validación de continuidad del juego mientras ambos jugadores tengan vida por encima de 0
while hp_gladiator > 0 and hp_enemy > 0:
    # Se imprime por pantalla al inicio de cada vuelta el HP de ambos jugadores y pociones.
    print(
        f"{nombre_gladiador} (HP: {hp_gladiator}) VS ENEMIGO (HP: {hp_enemy}) | POCIONES: {hp_potions}"
    )

    # Se imprime menú con opciones a realizar.
    print(
        """
    1. Ataque Pesado
    2. Ráfaga Veloz
    3. Curar

    ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓
    """
    )
    # Solicito al usuario que ingrese una opción del menú.
    menu_selection_str = input("Seleccione una opción del menú: ").strip()

    # ! Validamos que sea un valor numérico del 1 al 3.
    while not menu_selection_str.isdigit() or not int(menu_selection_str) in (
        1,
        2,
        3,
    ):  # En definitiva, mientras el valor ingresado no sea numérico y este entre valores 1 al 3, muestro error y solicito nuevamente.
        print("¡Error: debes ingresar un valor válido!")
        menu_selection_str = input("Seleccione una opción del menú (1/3): ")

    # Convierto a int la selección del menú
    menu_selection = int(menu_selection_str)

    # * Lógica de los ataques
    critic_damage = (
        heavy_damage * 1.5
    )  # Inicializamos la variable del daño crítico. Por fuera del condicional, ya que es un valor fijo.

    if menu_selection == 1:
        if hp_enemy >= 20:
            hp_enemy -= heavy_damage
            print(f"¡Atacaste al enemigo por {heavy_damage} puntos de daño!")
            hp_gladiator -= basic_enemy_damage
            print(f"¡El enemigo te atacó por {basic_enemy_damage} puntos de daño!")
            pass
        elif hp_enemy < 20:
            print(
                f"¡Haz realizado un ataque crítico al enemigo por {critic_damage} puntos de daño! ⚔️"
            )
            hp_enemy -= critic_damage
            hp_gladiator -= basic_enemy_damage
            print(f"¡El enemigo te atacó por {basic_enemy_damage} puntos de daño!")
            pass
    elif menu_selection == 2:
        print("¡Inicias una ráfaga de golpes!")
        for i in range(0, 3):
            hp_enemy -= 5
            print("→ Golpe conectado por 5 de daño.")
    elif menu_selection == 3:
        if hp_potions > 0:
            hp_gladiator += 30
            if hp_gladiator > 100:
                hp_gladiator = 100
            hp_potions -= 1
            hp_gladiator -= basic_enemy_damage
            print(f"¡El enemigo te atacó por {basic_enemy_damage} puntos de daño!")
        else:
            print("¡No quedan pociones!")
            hp_gladiator -= basic_enemy_damage
            print(f"¡El enemigo te atacó por {basic_enemy_damage} puntos de daño!")

# Mesanjes de derrota o victoria más un empate (aunque no se solicita esta parte, me parecio interesante por si se da).
if hp_gladiator > 0 and hp_enemy <= 0:
    print(f"¡VICTORIA! ⚔️  {nombre_gladiador} ha ganado la batalla.")
elif hp_gladiator <= 0 and hp_enemy > 0:
    print("💀 DERROTA. Has caído en combate.")
else:
    print("⚖️ ¡Empate! Ambos combatientes han caído.")

# Me gusto mucho desarrollar este último ejercicio. Sé que estoy muy verde, pero trato de aprender lo mejor posibles sin trampas. Mi meta es aprender de verdad programación.
# Se qué quizás mi código sea algo redundante, pero lo revisé durante más de 2 días antes de entregarlo. Espero un feedback con mejoras o en qué me falta prestar atención. Gracias!!!