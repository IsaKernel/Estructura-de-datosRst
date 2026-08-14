# 🍽️ Sistema de Restaurante — restaurante_app


**👤 Estudiante:** Cueva Ochoa Sabrina Isabel
**📚 Asignatura:** Programación Orientada a Objetos
**🗓️ Actividad:** Semana 9 — Aplicación de estructuras de datos (`list`, `tuple`, `dict`, `set`)

---

## 📖 Descripción del sistema

`restaurante_app` es un sistema de consola para la administración básica de
un restaurante. Permite registrar, buscar, actualizar, eliminar y
listar productos, así como registrar y listar usuarios . Todos los datos
se mantienen en memoria mientras el programa se ejecuta: no utiliza bases de
datos, archivos externos ni interfaces gráficas. El proyecto mantiene una
arquitectura modular, separando modelos, servicios y la interacción por
consola.

---

## 🗂️ Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

---

## 🧩 Responsabilidad de los componentes

| Archivo | Responsabilidad |
|---|---|
|  `modelos/producto.py` | Clase `Producto` (código, nombre, categoría, precio). Valida cada atributo mediante `@property`/`@setter`. |
|  `modelos/usuario.py` | Clase `Usuario` (identificación, nombre, correo, celular), con el mismo esquema de validación por propiedades. |
|  `servicios/restaurante.py` | Clase `Restaurante`. Único lugar del proyecto donde se administran las colecciones: registrar, buscar, actualizar, eliminar y listar productos; registrar y listar usuarios; obtener categorías únicas. Controla duplicados. |
|  `main.py` | Punto de arranque. Muestra el menú, pide datos con `input()`, crea los objetos y delega toda la lógica al servicio `Restaurante`. |

---

## 🧱 Uso de las estructuras de datos

### 📋 `list` — colecciones dinámicas
En `Restaurante` se mantienen `self._productos` y `self._usuarios` como
listas. Se usan porque la cantidad de productos y usuarios **cambia**
durante la ejecución (se agregan, actualizan o eliminan), y porque es
necesario recorrerlas para buscar, listar o verificar duplicados.

### 🔒 `tuple` — información estable
En `main.py`, `OPCIONES_MENU` es una tupla de pares `(código, descripción)`
con las opciones del menú principal. Se usa tupla porque esas opciones **no
cambian** mientras el programa corre; el usuario elige entre ellas, pero no
las modifica.

### 🔑 `dict` — relación clave → valor
También en `main.py`, `acciones` asocia cada código de opción del menú
(`"1"`, `"2"`, ...) con la función que la resuelve. Esto reemplaza una
cadena larga de `if/elif` por una búsqueda directa: `acciones.get(opcion)` ⚡.

### 🎯 `set` — valores únicas
En `Restaurante.obtener_categorias_unicas()` se construye un conjunto con
las categorías de los productos registrados. Se usa set porque el objetivo
es mostrar cada categoría **una sola vez**, sin importar cuántos productos
la compartan; una lista permitiría duplicados.

---

## ▶️ Ejecución

Desde la carpeta `restaurante_app/`:

```bash
python3 main.py
```

No requiere librerías externas ni instalación adicional. 

---

## 💭 Reflexión

Elegir la estructura de datos correcta no es cualquier cosa: cada una
comunica una intención distinta y evita errores de forma distinta. Una
**lista**, deja claro que la colección cambiará con el tiempo; una
**tupla**, comunica que esos datos deben permanecer fijos, y si alguien
intentara modificarla por error, Python lo impediría. Un **diccionario** 
expresa directamente una relación de búsqueda (clave → valor) sin necesidad
de recorrer nada. Un **conjunto**  garantiza unicidad sin tener que
programar esa lógica a mano. 
Usar la estructura equivocada —por ejemplo, una
lista para las opciones del menú, o una lista para las categorías— no
necesariamente rompe el programa de inmediato, pero abre la puerta a datos
duplicados, modificaciones accidentales o código más largo del necesario para lograr lo que la estructura correcta ya resuelve de forma natural.

