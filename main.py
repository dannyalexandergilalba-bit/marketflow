from inventario import mostrar_productos
from ventas import registrar_venta
from login import iniciar_sesion

while True:
    print("\n=== MARKETFLOW ===")
    print("1. Iniciar sesión")
    print("2. Ver inventario")
    print("3. Registrar venta")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        iniciar_sesion()

    elif opcion == "2":
        mostrar_productos()

    elif opcion == "3":
        registrar_venta()

    elif opcion == "4":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")