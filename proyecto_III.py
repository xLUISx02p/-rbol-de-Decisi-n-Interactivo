#Elaborado por: Luis Miguel Valerio González y Oliver Cortés Chavarría
############################################################################
# LIBRERIAS
############################################################################

import tkinter as tk
from tkinter import filedialog, messagebox
import os

############################################################################
# CONSTANTES
############################################################################

TITULO_JUEGO="Adivina en qué estoy pensando"

############################################################################
# VARIABLES GLOBALES
############################################################################

juego=[]
juego_en_juego= []
camino=[]

adivino=""

cuenta=0
respuesta_nueva=""
pregunta_nueva=""

######################################################################
# VALIDACIONES DE TIPO
######################################################################

#------------------------------------------------------------------------
# is_lista
# Descripción: Indica si un texto, al evaluarlo, produce una lista.
# E: str_value: texto (str).
# S: True si el texto se evalúa como lista, False si no (o si no se puede evaluar).
# R: El texto debe venir de un archivo del propio programa, porque se evalúa con eval().
#------------------------------------------------------------------------
def is_lista(str_value):
    try:
        eval_value=eval(str_value)
        if type(eval_value)==list:
            return True
        return False
    except:
        return False

#------------------------------------------------------------------------
# es_entero
# Descripción: Indica si un valor se puede convertir a entero.
# E: value: un valor cualquiera.
# S: True si int(value) funciona, False si no.
#------------------------------------------------------------------------
def es_entero(value):
        try:
                integer = int(value)
                return True
        except:
                return False

#------------------------------------------------------------------------
# is_dicc
# Descripción: Indica si un texto, al evaluarlo, produce un diccionario.
# E: str_value: texto (str).
# S: True si el texto se evalúa como diccionario, False si no (o si no se puede evaluar).
# R: El texto debe venir de un archivo del propio programa, porque se evalúa con eval().
#------------------------------------------------------------------------
def is_dicc(str_value):
    try:
        eval_value=eval(str_value)
        if type(eval_value)==dict:
            return True
        return False
    except:
        return False

#------------------------------------------------------------------------
# arbol
# Descripción: Construye la representación de lista de 3 elementos de un nodo del árbol.
# E: centro: texto de la pregunta; hijoizquierdo: rama Sí; hijoderecho: rama No.
# S: El valor centro si ambos hijos están vacíos, o la lista [centro, hijoizquierdo, hijoderecho].
#------------------------------------------------------------------------
def arbol (centro, hijoizquierdo, hijoderecho):
    if hijoizquierdo == [] and hijoderecho == []:
        return centro
    else:
        return [centro] + [hijoizquierdo] + [hijoderecho]

######################################################
# Clase Arbol
######################################################
# Un objeto Arbol guarda la estructura de lista de 3 elementos [raiz, hijo izquierdo,
# hijo derecho] y contiene todas las operaciones para manejarla.
class Arbol:

    #------------------------------------------------------------------------
    # __init__
    # Descripción: Inicializa un objeto Arbol con su estructura interna.
    # E: estructura: lista de 3 elementos [raiz, izq, der], str (hoja) o [] (vacío).
    # S: Ninguna.
    #------------------------------------------------------------------------
    def __init__(self, estructura):
        self.estructura = estructura

    #------------------------------------------------------------------------
    # atomo
    # Descripción: Indica si la estructura actual es una hoja (respuesta final) o un subárbol.
    # E: Ninguna.
    # S: True si la estructura no es una lista, False si es una lista.
    #------------------------------------------------------------------------
    def atomo(self):
        return not type(self.estructura) == list

    #------------------------------------------------------------------------
    # raiz
    # Descripción: Obtiene el texto de la pregunta o respuesta en la raíz del árbol actual.
    # E: Ninguna.
    # S: El texto de la raíz (str) o [] si el árbol está vacío.
    #------------------------------------------------------------------------
    def raiz(self):
        if self.atomo():
            return self.estructura
        if len(self.estructura) == 0:
            return []
        return self.estructura[0]

    #------------------------------------------------------------------------
    # hijoizq
    # Descripción: Obtiene la estructura cruda de la rama izquierda (Sí).
    # E: Ninguna.
    # S: Lista o string del hijo izquierdo, o [] si no tiene.
    #------------------------------------------------------------------------
    def hijoizq(self):
        if self.atomo() or len(self.estructura) < 2:
            return []
        return self.estructura[1]

    #------------------------------------------------------------------------
    # hijoder
    # Descripción: Obtiene la estructura cruda de la rama derecha (No).
    # E: Ninguna.
    # S: Lista o string del hijo derecho, o [] si no tiene.
    #------------------------------------------------------------------------
    def hijoder(self):
        if self.atomo() or len(self.estructura) < 3:
            return []
        return self.estructura[2]

    #------------------------------------------------------------------------
    # izquierdo
    # Descripción: Devuelve el hijo izquierdo encapsulado como un nuevo objeto Arbol.
    # E: Ninguna.
    # S: Instancia de Arbol correspondiente a la rama Sí.
    #------------------------------------------------------------------------
    def izquierdo(self):
        return Arbol(self.hijoizq())

    #------------------------------------------------------------------------
    # derecho
    # Descripción: Devuelve el hijo derecho encapsulado como un nuevo objeto Arbol.
    # E: Ninguna.
    # S: Instancia de Arbol correspondiente a la rama No.
    #------------------------------------------------------------------------
    def derecho(self):
        return Arbol(self.hijoder())
    
    #------------------------------------------------------------------------
    # anhadir_elementos
    # Descripción: Reemplaza recursivamente la respuesta incorrecta (adivino) por una nueva
    #    pregunta con dos ramas: el nuevo elemento y la respuesta anterior.
    # E: pregunta: nueva pregunta (str); elemento: nueva respuesta (str); adivino: respuesta
    #    incorrecta (str); lado_izq: True si el nuevo elemento va en Sí, False si va en No.
    # S: Nueva estructura de lista del árbol actualizado.
    #------------------------------------------------------------------------
    def anhadir_elementos(self,pregunta,elemento,adivino,lado_izq):
        if self.estructura==[]:
            return []
        elif self.estructura==adivino:
            if lado_izq:
                return arbol(pregunta,elemento,adivino)
            else:
                return arbol(pregunta,adivino,elemento)
        else:
            return arbol(self.raiz(),self.izquierdo().anhadir_elementos(pregunta,elemento,adivino,lado_izq),self.derecho().anhadir_elementos(pregunta,elemento,adivino,lado_izq))
            


#########################
# GUARDAR DATOS
#########################

# Encargada de guardar y cargar el árbol de decisión en archivos .txt,
# validando que el archivo exista, no esté vacío y tenga una estructura válida.
class GestorArchivos:

    #------------------------------------------------------------------------
    # __init__
    # Descripción: Inicializa el gestor con una ruta de archivo por defecto para guardado automático.
    # E: ruta_defecto: ruta del archivo .txt por defecto (str).
    # S: Ninguna.
    #------------------------------------------------------------------------
    def __init__(self, ruta_defecto='arbol_guardado.txt'):
        self.ruta_actual = ruta_defecto

    #------------------------------------------------------------------------
    # _validar_estructura
    # Descripción: Verifica recursivamente que el contenido leído sea una hoja (str no vacío)
    #    o un nodo de pregunta válido de 3 elementos [pregunta, rama_si, rama_no].
    # E: est: estructura evaluada desde el archivo (list o str).
    # S: True si cumple la estructura de árbol binario válido, False en caso contrario.
    #------------------------------------------------------------------------
    def _validar_estructura(self, est):
        if isinstance(est, str):
            return len(est.strip()) > 0
        if isinstance(est, list) and len(est) == 3:
            pregunta, izq, der = est
            return (
                isinstance(pregunta, str)
                and len(pregunta.strip()) > 0
                and self._validar_estructura(izq)
                and self._validar_estructura(der)
            )
        return False
    
    #------------------------------------------------------------------------
    # guardar
    # Descripción: Guarda la estructura actual del árbol de decisión en un archivo .txt.
    # E: arbol: instancia de la clase Arbol; ruta: ruta opcional de destino (str o None).
    # S: Ninguna (escribe el archivo en disco y actualiza ruta_actual).
    # R: Lanza IOError si ocurre un problema de permisos o escritura en disco.
    #------------------------------------------------------------------------
    def guardar(self, arbol, ruta=None):
        destino = ruta if ruta else self.ruta_actual
        try:
            with open(destino, "w", encoding="utf-8") as archivo:
                archivo.write(repr(arbol.estructura))
            self.ruta_actual = destino
        except Exception as error:
            raise IOError(f"No se pudo guardar el archivo: {error}")

    #------------------------------------------------------------------------
    # cargar
    # Descripción: Lee y valida un archivo .txt para reconstruir un objeto Arbol.
    # E: ruta: ruta del archivo .txt seleccionado por el usuario (str).
    # S: Nueva instancia de Arbol con la estructura cargada.
    # R: Lanza FileNotFoundError si no existe o ValueError si está vacío o corrupto.
    #------------------------------------------------------------------------
    def cargar(self, ruta):
        if not os.path.exists(ruta):
            raise FileNotFoundError("El archivo seleccionado no existe.")
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read().strip()
        if not contenido:
            raise ValueError("El archivo está vacío.")
        try:
            estructura = eval(contenido)
        except Exception:
            raise ValueError("El archivo tiene un formato corrupto o inválido.")
        if not self._validar_estructura(estructura):
            raise ValueError("La estructura del archivo no corresponde a un árbol binario válido.")
        self.ruta_actual = ruta
        return Arbol(estructura)

carpeta_script = os.path.dirname(os.path.abspath(__file__))
gestor = GestorArchivos(os.path.join(carpeta_script, "arbol_guardado.txt"))
            


######################################################################
# INTERFAZ: PANTALLA DE INICIO
######################################################################

#------------------------------------------------------------------------
# iniciar_partida
# Descripción: Inicia una nueva partida desde la raíz del árbol actual y muestra la pantalla de juego.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def iniciar_partida():
    global juego,juego_en_juego,adivino,camino
    adivino=""
    camino=[]
    juego_en_juego=Arbol(juego.copy())
    frame_menu_inicio.pack_forget()
    var_pregunta.set(juego_en_juego.raiz())
    frame_juego.pack(expand=True,padx=40,pady=40)

#------------------------------------------------------------------------
# cargar_arbol
# Descripción: Abre el explorador de archivos, carga un árbol desde un .txt mediante
#    GestorArchivos y actualiza el juego actual; muestra error si el archivo es inválido.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def cargar_arbol():
    global juego, juego_en_juego
    ruta = filedialog.askopenfilename(
        title="Seleccionar árbol",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )
    if not ruta:
        return
    try:
        arbol_cargado = gestor.cargar(ruta)
        juego = arbol_cargado.estructura
        juego_en_juego = Arbol(juego.copy())
        messagebox.showinfo("Éxito", "Árbol cargado correctamente.")
    except Exception as error:
        messagebox.showerror("Error al cargar", f"{error}\nSe continuará con el árbol actual.")
    

#------------------------------------------------------------------------
# menu_salir
# Descripción: Botón Salir: cierra la ventana.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def menu_salir():
    root.destroy()

#------------------------------------------------------------------------
# mostrar_instrucciones
# Descripción: Dibuja en frame_menu_inicio las instrucciones del juego, cada una con un círculo
#    de color numerado.
# E: Ninguna.
# S: Ninguna (agrega los elementos al frame).
#------------------------------------------------------------------------
def mostrar_instrucciones():
    instrucciones = [    ["Piensa en algo", "Elige un elemento y no lo digas."],    ["Responde Sí o No", "La aplicación te hará preguntas para descubrirlo."],    ["Enséñale", "Si no adivina, agrega la respuesta correcta y una pregunta nueva."],]
    colores = ["#62a8ed", "#61bf65", "#ff8a32"]
    for i, [titulo, descripcion] in enumerate(instrucciones, start=1):
        fila = tk.Frame(frame_menu_inicio, bg="white")
        fila.pack(fill="x", pady=6)

        circulo = tk.Canvas(fila, width=30, height=30, bg="white", highlightthickness=0)
        circulo.create_oval(1, 1, 29, 29, fill=colores[i - 1], outline="")
        circulo.create_text(15, 15, text=str(i), fill="white", font=("Arial", 12, "bold"))
        circulo.grid(row=0, column=0, rowspan=2, padx=(0, 10), sticky="n")

        tk.Label(fila, text=titulo, font=("Arial", 10, "bold"), fg="#24324a", bg="white").grid(row=0, column=1, sticky="w")
        tk.Label(fila, text=descripcion, font=("Arial", 9), fg="#64748b", bg="white", wraplength=230, justify="left").grid(row=1, column=1, sticky="w")

#------------------------------------------------------------------------
# crear_botones_menu_inicio
# Descripción: Crea los botones de la pantalla de inicio: iniciar partida, cargar árbol y salir.
# E: Ninguna.
# S: Ninguna (agrega los botones a frame_menu_inicio).
#------------------------------------------------------------------------
def crear_botones_menu_inicio():
    opciones_menu = [    ("Iniciar partida", "#3985ed", "white", iniciar_partida),    ("Cargar árbol desde archivo", "#62b5ee", "#174b78", cargar_arbol),    ("Salir", "#eef2f7", "#24324a", menu_salir),]
    for texto, color_fondo, color_texto, comando in opciones_menu:
        boton = tk.Button(frame_menu_inicio, text=texto, font=("Arial", 9, "bold"), fg=color_texto, bg=color_fondo, activeforeground=color_texto, activebackground=color_fondo, relief="flat", anchor="w", padx=8, pady=6, width=34, command=comando)
        boton.pack(fill="x", pady=2)
        
######################################################################
# INTERFAZ: PANTALLA DE INTRODUCIR
######################################################################

#------------------------------------------------------------------------
# ocultar_introducir
# Descripción: Oculta el campo de texto y el botón Introducir.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def ocultar_introducir():
    campo_entrada.pack_forget()
    boton_introducir.pack_forget()

#------------------------------------------------------------------------
# poner_introducir
# Descripción: Muestra el campo de texto y el botón Introducir, y oculta los botones Sí y No.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def poner_introducir():
    frame_botones2.pack_forget()
    campo_entrada.pack(pady=(0,15))
    boton_introducir.pack()

#------------------------------------------------------------------------
# pedir_respuesta
# Descripción: Pide el elemento en que estaba pensando el usuario.
# E: Ninguna (lee la entrada de la GUI).
# S: Ninguna (guarda el texto en respuesta_nueva y pasa al siguiente paso).
# R: El texto no puede estar vacío.
#------------------------------------------------------------------------
def pedir_respuesta():
    global cuenta,respuesta_nueva
    entrada=var_entrada.get().strip()
    var_pregunta.set("¿En qué estabas pensando?")
    if entrada!="":
        respuesta_nueva=entrada
        cuenta+=1
        var_entrada.set("")
        sub_menu_introducir()

#------------------------------------------------------------------------
# pedir_pregunta
# Descripción: Pide una pregunta que diferencie la respuesta nueva de la que se intentó adivinar.
# E: Ninguna (lee la entrada de la GUI).
# S: Ninguna (guarda el texto en pregunta_nueva y pasa al siguiente paso).
# R: El texto no puede estar vacío.
#------------------------------------------------------------------------
def pedir_pregunta():
    global cuenta,pregunta_nueva
    entrada=var_entrada.get().strip()
    var_pregunta.set(f"Escribe una pregunta que diferencie {respuesta_nueva} de {adivino}.")
    if entrada!="":
        pregunta_nueva=entrada
        cuenta+=1
        var_entrada.set("")
        sub_menu_introducir()

#------------------------------------------------------------------------
# sub_menu_introducir
# Descripción: Pasos de la pantalla de introducir (según cuenta): respuesta nueva, pregunta nueva
#    y elección de Sí o No para la respuesta nueva.
# E: Ninguna (usa cuenta).
# S: Ninguna.
#------------------------------------------------------------------------
def sub_menu_introducir():
    global cuenta
    if cuenta==0:
        pedir_respuesta()
    elif cuenta==1:
        pedir_pregunta()
    elif cuenta==2:
        var_pregunta.set(f"Para {respuesta_nueva}, ¿la respuesta es Sí o No?")
        ocultar_introducir()
        frame_botones2.pack()

#------------------------------------------------------------------------
# si2
# Descripción: Botón Sí de la última pregunta. Inserta la respuesta nueva en la rama
#    izquierda (Sí) de la nueva pregunta, guarda el árbol automáticamente y vuelve al inicio.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def si2():
    global adivino, pregunta_nueva, respuesta_nueva, juego
    juego = Arbol(juego.copy()).anhadir_elementos(pregunta_nueva, respuesta_nueva, adivino, True)
    try:
        gestor.guardar(Arbol(juego))
    except Exception as error:
        messagebox.showerror("Error al guardar", str(error))
    frame_entradas.pack_forget()
    frame_menu_inicio.pack(expand=True, padx=40, pady=40)


#------------------------------------------------------------------------
# no2
# Descripción: Botón No de la última pregunta. Inserta la respuesta nueva en la rama
#    derecha (No) de la nueva pregunta, guarda el árbol automáticamente y vuelve al inicio.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def no2():
    global adivino, pregunta_nueva, respuesta_nueva, juego
    juego = Arbol(juego.copy()).anhadir_elementos(pregunta_nueva, respuesta_nueva, adivino, False)
    try:
        gestor.guardar(Arbol(juego))
    except Exception as error:
        messagebox.showerror("Error al guardar", str(error))
    frame_entradas.pack_forget()
    frame_menu_inicio.pack(expand=True, padx=40, pady=40)

######################################################################
# INTERFAZ: Juego
######################################################################

#------------------------------------------------------------------------
# no
# Descripción: Avanza por la rama derecha (No) del árbol actual. Si llega a una hoja,
#    intenta adivinar; si el usuario rechaza la adivinanza, inicia el flujo de aprendizaje.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def no():
    global juego_en_juego,adivino,cuenta,camino
    rama_derecha= juego_en_juego.derecho()
    if isinstance(rama_derecha.estructura,str):
        var_pregunta.set(f"¿Estabas pensando en {rama_derecha.estructura}?")
        adivino= rama_derecha.estructura
        juego_en_juego= rama_derecha
    elif rama_derecha.estructura==[]:
        cuenta=0
        var_entrada.set("")
        frame_juego.pack_forget()
        poner_introducir()
        frame_entradas.pack(expand=True,padx=40,pady=40)
        sub_menu_introducir()
    else:
        juego_en_juego= rama_derecha
        camino.append(juego_en_juego.raiz())
        var_pregunta.set(juego_en_juego.raiz())        
               
#------------------------------------------------------------------------
# si
# Descripción: Avanza por la rama izquierda (Sí) del árbol actual. Si llega a una hoja,
#    intenta adivinar; si el usuario confirma la adivinanza, muestra mensaje de victoria.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def si():
    global juego_en_juego,adivino,camino
    rama_izquierda= juego_en_juego.izquierdo()
    if isinstance(rama_izquierda.estructura,str):
        var_pregunta.set(f"¿Estabas pensando en {rama_izquierda.estructura}?")
        adivino= rama_izquierda.estructura
        juego_en_juego= rama_izquierda
    elif rama_izquierda.estructura==[]:
        messagebox.showinfo("¡Gané!", f"¡Adiviné! Estabas pensando en {adivino}.")
        frame_juego.pack_forget()
        frame_menu_inicio.pack(expand=True,padx=40,pady=40)
    else:
        juego_en_juego= rama_izquierda
        camino.append(juego_en_juego.raiz())
        var_pregunta.set(juego_en_juego.raiz())    
    



#########################
#Cargar archivos y otros
#########################

juego= ['¿Es un animal?', ['¿Maulla?', 'Gato', ['¿Vuela?', 'Aguila', ['¿Ladra?', 'Perro', 'Pez']]], ['¿Es suave?', ['¿Se usa para dormir?', 'cama', 'Ropa'], ['¿Es electronico?', 'Computadora', ['¿Es algo publico?', ['¿Los niños se divierten hay?', 'Parque', 'Calle'], 'Pared']]]]
juego_en_juego= Arbol(juego.copy())

############################################################################
# Ventana
############################################################################

#Se crea la ventana
root= tk.Tk()
root.title(TITULO_JUEGO)
root.config(bg="#B4F0E6")

#Frame del menu de inicio
frame_menu_inicio=tk.Frame(root,bg="white",padx=20,pady=20)

tk.Label(frame_menu_inicio,text=TITULO_JUEGO,font=("Arial",18,"bold"),fg="#24324a",bg="white",wraplength=300,justify="center").pack(pady=(0,15))

mostrar_instrucciones()

tk.Frame(frame_menu_inicio,bg="#4fbd61",height=7).pack(fill="x",pady=(10,12))

crear_botones_menu_inicio()

#Frame de la pantalla de juego: la pregunta arriba y los botones Sí y No abajo
frame_juego=tk.Frame(root,bg="white",padx=20,pady=20)

var_pregunta=tk.StringVar()

label_pregunta=tk.Label(frame_juego,textvariable=var_pregunta,font=("Arial",18,"bold"),fg="#24324a",bg="white",width=24,height=4,wraplength=300,justify="center")
label_pregunta.grid(row=0,column=0,columnspan=2,pady=(0,15))

boton_si=tk.Button(frame_juego,text="Sí",font=("Arial",12,"bold"),fg="white",bg="#24ae69",activeforeground="white",activebackground="#24ae69",command=si,relief="flat",pady=6,width=12)
boton_si.grid(row=1,column=0,padx=5)

boton_no=tk.Button(frame_juego,text="No",font=("Arial",12,"bold"),fg="white",bg="#ff4f5e",activeforeground="white",activebackground="#ff4f5e",command=no,relief="flat",pady=6,width=12)
boton_no.grid(row=1,column=1,padx=5)

frame_menu_inicio.pack(expand=True,padx=40,pady=40)

#Frame introducir objeto y pregunta
frame_entradas=tk.Frame(root,bg="white",padx=20,pady=20)

var_entrada=tk.StringVar()

tk.Label(frame_entradas,textvariable=var_pregunta,font=("Arial",18,"bold"),fg="#24324a",bg="white",width=24,height=4,wraplength=300,justify="center").pack(pady=(0,15))

campo_entrada=tk.Entry(frame_entradas,textvariable=var_entrada,font=("Arial",14),width=26,justify="center",relief="solid",bd=1)

boton_introducir=tk.Button(frame_entradas,text="Introducir",font=("Arial",12,"bold"),fg="white",bg="#3985ed",activeforeground="white",activebackground="#3985ed",command=sub_menu_introducir,relief="flat",pady=6,width=12)

#Botones Sí y No de la última pregunta
frame_botones2=tk.Frame(frame_entradas,bg="white")

boton_si2=tk.Button(frame_botones2,text="Sí",font=("Arial",12,"bold"),fg="white",bg="#24ae69",activeforeground="white",activebackground="#24ae69",command=si2,relief="flat",pady=6,width=12)
boton_si2.grid(row=0,column=0,padx=5)

boton_no2=tk.Button(frame_botones2,text="No",font=("Arial",12,"bold"),fg="white",bg="#ff4f5e",activeforeground="white",activebackground="#ff4f5e",command=no2,relief="flat",pady=6,width=12)
boton_no2.grid(row=0,column=1,padx=5)


root.mainloop()