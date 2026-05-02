import sys

# Lista global para almacenar los productos (cada producto será un diccionario con 'nombre' y 'precio')
productos = []

def agregar_producto():
    print("\n--- Agregar Producto ---")
    nombre = input("Ingrese el nombre del producto: ")
    try:
        precio = float(input(f"Ingrese el precio de '{nombre}': "))
        if precio < 0:
            print("El precio no puede ser negativo.")
            return
        productos.append({"nombre": nombre, "precio": precio})
        print(f"Producto '{nombre}' agregado exitosamente con precio ${precio:.2f}")
    except ValueError:
        print("Error: Por favor ingrese un precio válido (número).")

def mostrar_productos():
    print("\n--- Lista de Productos ---")
    if not productos:
        print("No hay productos registrados en el sistema.")
        return
    for indice, producto in enumerate(productos):
        print(f"{indice + 1}. {producto['nombre']} - ${producto['precio']:.2f}")

def realizar_venta():
    print("\n--- Realizar Venta ---")
    if not productos:
        print("No hay productos disponibles. Por favor agregue productos primero.")
        return
    
    total = 0.0
    carrito = []
    
    while True:
        mostrar_productos()
        print("0. Finalizar venta y ver el total")
        
        seleccion = input("\nSeleccione el número del producto a comprar (o 0 para terminar): ")
        
        try:
            opcion = int(seleccion)
            if opcion == 0:
                break
            elif 1 <= opcion <= len(productos):
                producto_seleccionado = productos[opcion - 1]
                carrito.append(producto_seleccionado)
                total += producto_seleccionado['precio']
                print(f"-> Añadido: {producto_seleccionado['nombre']} (${producto_seleccionado['precio']:.2f})")
                print(f"-> Subtotal: ${total:.2f}")
            else:
                print("Número de producto inválido. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número válido de la lista.")
            
    print("\n--- Ticket de Compra ---")
    if carrito:
        for item in carrito:
            print(f"- {item['nombre']}: ${item['precio']:.2f}")
        print("-" * 25)
        print(f"TOTAL A PAGAR: ${total:.2f}")
    else:
        print("No se seleccionó ningún producto. Venta cancelada.")

def menu():
    while True:
        print("\n" + "="*30)
        print("  SISTEMA DE PULPERÍA")
        print("="*30)
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Realizar venta")
        print("4. Salir")
        print("="*30)
        
        opcion = input("Seleccione una opción (1-4): ")
        
        if opcion == '1':
            agregar_producto()
        elif opcion == '2':
            mostrar_productos()
        elif opcion == '3':
            realizar_venta()
        elif opcion == '4':
            print("Saliendo del sistema... ¡Que tenga un buen día!")
            sys.exit(0)
        else:
            print("Opción inválida. Por favor, seleccione un número del 1 al 4.")

if __name__ == "__main__":
    menu()
