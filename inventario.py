productos = [
    {"nombre": "Laptop", "cantidad": 10},
    {"nombre": "Mouse", "cantidad": 25},
    {"nombre": "Teclado", "cantidad": 15}
]

def mostrar_productos():
    print("\n=== INVENTARIO ===")

    for producto in productos:
        print(f"{producto['nombre']} - Cantidad: {producto['cantidad']}")