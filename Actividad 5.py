IVA_TASA = 0.16
DESCUENTO_ESTUDIANTE = 0.25
TARIFA_KWH = 2.50
CUOTA_FIJA_ELECTRICA = 40.0


def leer_entero_no_negativo(mensaje, permitir_cero=True):
    while True:
        try:
            valor = int(input(mensaje))
            if permitir_cero and valor >= 0:
                return valor
            if not permitir_cero and valor > 0:
                return valor
            print("Error: ingrese un número válido (no se permiten valores negativos).")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def leer_flotante_no_negativo(mensaje, permitir_cero=True, minimo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"Error: el valor no puede ser menor que {minimo:.2f}.")
                continue
            if permitir_cero and valor >= 0:
                return valor
            if not permitir_cero and valor > 0:
                return valor
            print("Error: ingrese un número válido (no se permiten valores negativos).")
        except ValueError:
            print("Error: debe ingresar un número válido.")


def leer_si_no(mensaje):
    while True:
        resp = input(mensaje).strip().lower()
        if resp in ("si", "sí", "s"):
            return True
        if resp in ("no", "n"):
            return False
        print("Error: responda 'Sí' o 'No'.")


def mostrar_menu():
    print("\n" + "=" * 36)
    print("       SISTEMA MULTIFUNCIONAL")
    print("=" * 36)
    print("1. Cotizador de productos")
    print("2. Sistema de tarifas de museo")
    print("3. Registro diario de ventas")
    print("4. Calculadora de consumo eléctrico")
    print("0. Salir")
    print("=" * 36)


def cotizador_productos():
    print("\n--- 1. COTIZADOR DE PRODUCTOS ---")
    productos = []
    subtotal_general = 0.0

    for i in range(1, 4):
        nombre = input(f"Nombre del producto {i}: ").strip()
        while not nombre:
            print("Error: el nombre del producto no puede estar vacío.")
            nombre = input(f"Nombre del producto {i}: ").strip()

        precio = leer_flotante_no_negativo(f"Precio unitario de '{nombre}': $", permitir_cero=True)
        cantidad = leer_entero_no_negativo(f"Cantidad de unidades de '{nombre}': ", permitir_cero=True)

        subtotal_prod = precio * cantidad
        subtotal_general += subtotal_prod
        productos.append((nombre, precio, cantidad, subtotal_prod))

    iva = subtotal_general * IVA_TASA
    total = subtotal_general + iva

    print("\n--- DETALLE DE LA COMPRA ---")
    for nombre, precio, cantidad, sub in productos:
        print(f"{nombre}: {cantidad} x ${precio:.2f} = ${sub:.2f}")
    print(f"Subtotal general : ${subtotal_general:.2f}")
    print(f"IVA (16%)        : ${iva:.2f}")
    print(f"Total a pagar    : ${total:.2f}")


def tarifas_museo():
    print("\n--- 2. SISTEMA DE TARIFAS DE MUSEO ---")
    edad = leer_entero_no_negativo("Edad del visitante: ", permitir_cero=True)
    es_estudiante = leer_si_no("¿Es estudiante? (Sí/No): ")

    if edad < 12:
        tarifa_base = 40.0
    elif edad <= 59:
        tarifa_base = 100.0
    else:
        tarifa_base = 60.0

    descuento = 0.0
    if es_estudiante and 12 <= edad <= 59:
        descuento = tarifa_base * DESCUENTO_ESTUDIANTE

    total_pagar = tarifa_base - descuento

    print("\n--- RESUMEN DE ENTRADA ---")
    print(f"Tarifa original  : ${tarifa_base:.2f}")
    print(f"Descuento        : ${descuento:.2f}")
    print(f"Total a pagar    : ${total_pagar:.2f}")


def registro_ventas():
    print("\n--- 3. REGISTRO DIARIO DE VENTAS ---")
    print("Ingrese el importe de cada venta (0 para terminar):")

    cantidad_ventas = 0
    total_vendido = 0.0
    hubo_venta_mayor_mil = False

    while True:
        monto = leer_flotante_no_negativo("Importe de venta (0 para salir del módulo): $", permitir_cero=True)
        if monto == 0:
            break
        cantidad_ventas += 1
        total_vendido += monto
        if monto >= 1000.0:
            hubo_venta_mayor_mil = True

    print("\n--- ESTADÍSTICAS DE VENTAS ---")
    print(f"Cantidad de ventas registradas: {cantidad_ventas}")
    print(f"Total vendido                 : ${total_vendido:.2f}")

    if cantidad_ventas > 0:
        promedio = total_vendido / cantidad_ventas
        print(f"Promedio por venta            : ${promedio:.2f}")
    else:
        print("Promedio por venta            : No existe un promedio calculable.")

    if hubo_venta_mayor_mil:
        print("Ventas de $1,000 o más        : Sí hubo al menos una venta de $1,000.00 o más.")
    else:
        print("Ventas de $1,000 o más        : No hubo ventas de $1,000.00 o más.")


def consumo_electrico():
    print("\n--- 4. CALCULADORA DE CONSUMO ELÉCTRICO ---")
    lectura_anterior = leer_flotante_no_negativo("Lectura anterior del medidor (kWh): ", permitir_cero=True)
    lectura_actual = leer_flotante_no_negativo(
        "Lectura actual del medidor (kWh): ",
        permitir_cero=True,
        minimo=lectura_anterior,
    )

    consumo = lectura_actual - lectura_anterior
    costo_consumo = consumo * TARIFA_KWH
    total = costo_consumo + CUOTA_FIJA_ELECTRICA

    print("\n--- RECIBO DE CONSUMO ELÉCTRICO ---")
    print(f"Lectura anterior : {lectura_anterior:.2f} kWh")
    print(f"Lectura actual   : {lectura_actual:.2f} kWh")
    print(f"Consumo          : {consumo:.2f} kWh")
    print(f"Costo consumo    : ${costo_consumo:.2f}")
    print(f"Cuota fija       : ${CUOTA_FIJA_ELECTRICA:.2f}")
    print(f"Total a pagar    : ${total:.2f}")


def main():
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Error: ingrese un número válido del 0 al 4.")
            continue

        if opcion == 1:
            cotizador_productos()
        elif opcion == 2:
            tarifas_museo()
        elif opcion == 3:
            registro_ventas()
        elif opcion == 4:
            consumo_electrico()
        elif opcion == 0:
            print("Saliendo del sistema multifuncional. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Seleccione una opción del 0 al 4.")


if __name__ == "__main__":
    main()