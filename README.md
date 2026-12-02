# Árbol-de-Decisión-Interactivo
Proyecto III taller  

# Adivina en qué estoy pensando

Juego de adivinanzas interactivo con interfaz gráfica desarrollado en Python y Tkinter. Funciona como un **sistema experto basado en un árbol binario de decisión**: realiza preguntas cerradas de **Sí** o **No** para deducir en qué está pensando el jugador y, cuando falla, aprende la respuesta nueva junto con una pregunta diferenciadora, guardando ese conocimiento de forma permanente.


## Características principales

* **Aprendizaje dinámico:** El árbol crece en tiempo de ejecución cada vez que el jugador le enseña un elemento nuevo.
* **Persistencia automática:** Los cambios se guardan automáticamente en disco (`.txt`) sin necesidad de guardar manualmente.
* **Carga de temáticas personalizadas:** Permite seleccionar cualquier archivo `.txt` válido desde el explorador de archivos del sistema operativo.
* **Validación contra archivos corruptos:** Verifica la existencia, contenido y estructura recursiva del árbol antes de cargarlo en memoria.
* **Sin dependencias externas:** Construido íntegramente con la biblioteca estándar de Python (`tkinter`, `os`).

---

## Requisitos e instalación

* **Python 3.8** o superior.
* **Tkinter** (incluido por defecto en las instalaciones oficiales de Python en Windows y macOS; en algunas distribuciones de Linux se instala con `sudo apt install python3-tk`).

### Ejecución
1. Cloná o descargá este repositorio en tu computadora.
2. Abrí una terminal dentro de la carpeta del proyecto.
3. Ejecutá el archivo principal:

1. Pantalla de inicio
Iniciar partida: Comienza el juego con el árbol cargado actualmente (por defecto usa un árbol general con animales, objetos y lugares).

Cargar árbol desde archivo: Abre el explorador de archivos para seleccionar un archivo .txt con otra temática (como animales, países, videojuegos, comidas o superhéroes).

Salir: Cierra el programa.

2. Durante la partida
Pensá en un elemento según la temática del árbol que estás usando y no lo digás.

Respondé cada pregunta que aparece en pantalla presionando Sí o No.

Cuando el juego llegue a una conclusión, te preguntará: «¿Estabas pensando en [elemento]?».

Si acertó, presioná Sí y volverás al menú principal.

Si se equivocó, presioná No para enseñarle la respuesta correcta.

3. Cómo enseñarle una respuesta nueva
Cuando el programa falla, te pedirá tres datos en pantalla:

¿En qué estabas pensando?: Escribí el elemento correcto y presioná Introducir.

Pregunta diferenciadora: Escribí una pregunta de Sí o No que sirva para distinguir tu elemento del que intentó adivinar el juego, y presioná Introducir.

Respuesta para tu elemento: Indicá si para el elemento que pensaste la respuesta a esa pregunta es Sí o No.

Al terminar, el juego guarda automáticamente lo que aprendió en el archivo .txt activo (arbol_guardado.txt si usaste el árbol por defecto, o el archivo temático que hayas cargado) y regresa al menú principal.