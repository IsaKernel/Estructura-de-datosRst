# main.py
# Punto de arranque del sistema de restaurante.
# Muestra el menu, pide los datos con input() y delega toda la
# administracion de datos al servicio Restaurante.

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

OPCIONES_MENU = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Listar usuarios"),
    ("8", "Mostrar categorías únicas"),
    ("9", "Salir"),
)

def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def mostrar_menu() -> None:
    print("\n===== SISTEMA DE RESTAURANTE =====")
    for numero, descripcion in OPCIONES_MENU:
        print(f"{numero}. {descripcion}")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- Registrar producto ---")
    codigo = pedir_texto("Código: ")
    nombre = pedir_texto("Nombre: ")
    categoria = pedir_texto("Categoría: ")
    precio_texto = pedir_texto("Precio: ")

    try:
        precio = float(precio_texto)
        producto = Producto(codigo, nombre, categoria, precio)
        registrado = restaurante.registrar_producto(producto)

        if registrado:
            print("Producto registrado correctamente.")
        else:
            print("El código ya se encuentra registrado.")
    except ValueError as error:
        print(error)


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n--- Buscar producto ---")
    codigo = pedir_texto("Código del producto: ")
    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n--- Actualizar producto ---")
    codigo = pedir_texto("Código del producto: ")

    if restaurante.buscar_producto(codigo) is None:
        print("Producto no encontrado.")
        return

    print("Deje un campo vacío si no desea modificarlo.")
    nuevo_nombre = pedir_texto("Nuevo nombre: ")
    nueva_categoria = pedir_texto("Nueva categoría: ")
    nuevo_precio_texto = pedir_texto("Nuevo precio: ")

    try:
        nuevo_precio = float(nuevo_precio_texto) if nuevo_precio_texto else None
        actualizado = restaurante.actualizar_producto(
            codigo,
            nuevo_nombre,
            nueva_categoria,
            nuevo_precio,
        )

        if actualizado:
            print("Producto actualizado correctamente.")
        else:
            print("Producto no encontrado.")
    except ValueError as error:
        print(error)


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n--- Eliminar producto ---")
    codigo = pedir_texto("Código del producto: ")
    eliminado = restaurante.eliminar_producto(codigo)

    if eliminado:
        print("Producto eliminado correctamente.")
    else:
        print("Producto no encontrado.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Lista de productos ---")
    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    for indice, producto in enumerate(productos):
        print(f"{indice + 1}. {producto}")

    primer_producto = productos[0]
    print(f"\nPrimer producto registrado: {primer_producto.nombre}")
    print(f"Total de productos: {restaurante.contar_productos()}")


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n--- Registrar usuario ---")
    identificacion = pedir_texto("Identificación: ")
    nombre = pedir_texto("Nombre: ")
    correo = pedir_texto("Correo: ")
    celular = pedir_texto("Celular (opcional): ")

    try:
        usuario = Usuario(identificacion, nombre, correo, celular)
        registrado = restaurante.registrar_usuario(usuario)

        if registrado:
            print("Usuario registrado correctamente.")
        else:
            print("La identificación ya se encuentra registrada.")
    except ValueError as error:
        print(error)


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n--- Lista de usuarios ---")
    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(f"{indice + 1}. {usuario}")


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n--- Categorías únicas ---")
    categorias = restaurante.obtener_categorias_unicas()

    if len(categorias) == 0:
        print("No hay categorías registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")

    categoria_consultada = pedir_texto("\nConsultar si existe una categoría (Enter para omitir): ")
    if categoria_consultada:
        if restaurante.existe_categoria(categoria_consultada):
            print("La categoría existe en el restaurante.")
        else:
            print("La categoría no existe en el restaurante.")


def main() -> None:
    restaurante = Restaurante()

    acciones = {
        "1": registrar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": listar_usuarios,
        "8": mostrar_categorias,
    }

    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opción: ")

        if opcion == "9":
            print("Gracias por utilizar el sistema de restaurante.")
            break

        accion = acciones.get(opcion)
        if accion is None:
            print("Opción inválida.")
        else:
            accion(restaurante)


if __name__ == "__main__":
    main()