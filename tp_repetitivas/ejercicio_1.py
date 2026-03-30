# * Ejercicio 1

# Solicitamos nombre del cliente
nombre = input("Cliente: ").strip()

# Validamos que solamente ingresen caracteres del alfabeto y no este vacio
while not nombre.isalpha() or nombre == "":
    print("¡Error: Ingresa un nombre no vacío y solo con letras!")
    nombre = input("Cliente: ").strip()

# Pedimos la cantidad de productos como string
cantidad_str = input("Ingresa la cantidad de productos: ").strip()

# Validar que la cantidad sea un entero positivo
while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("¡Error: Ingresa un número entero mayor a cero!")
    cantidad_str = input("Ingresa la cantidad de productos: ").strip()

# Convertimos la cantidad a entero una vez validado
cantidad_int = int(cantidad_str)

total_sin_descuento = 0
total_con_descuento = 0

# Crear un bucle para iterar todos los productos
for i in range(1, cantidad_int + 1):
    # Solicitar precio como string
    precio_str = input(f"Producto {i} - Precio: ").strip()

    # Validar que el precio fuera un entero mayor a cero
    while not precio_str.isdigit() or int(precio_str) == 0:
        print("¡Error: El precio debe ser un entero positivo!")
        precio_str = input(f"Producto {i} - Precio: ").strip()

    # Convertimos el string a entero
    precio_int = int(precio_str)

    print(f"Producto {i} - Precio ${precio_int}")

    # Consultamos si el producto tiene descuento
    desc = input("¿El producto tiene descuento? (S/N): ").strip().lower()

    # Validamos que solamente ingresen S o N
    while desc not in ("s", "n"):
        print("¡Error: Ingrese S para si o N para no!")
        desc = input("¿El producto tiene descuento? (S/N): ").strip().lower()

    # Almaceno los precios sin descuento
    total_sin_descuento += precio_int

    # Si corresponde, se aplica el %10 de descuento
    # Caso contrario, sumo precio a la variable precio final
    if desc == "s":
        precio_final = precio_int * 0.9
    else:
        precio_final = precio_int

    # Hago la sumatoria de los precios que aplican descuento
    total_con_descuento += precio_final

    # Imprimir producto con su respectivo precio
    print(f"prodcuto {i} - Precio: ${precio_final}")

# Calculamos el ahorro
ahorro_total = total_sin_descuento - total_con_descuento

# Calculamos el promedio
promedio = total_con_descuento / cantidad_int

# Mostramos por pantalla los resultados
print(f"Cliente: {nombre}")
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Total promedio: ${promedio:.2f}")
