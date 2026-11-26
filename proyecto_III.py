#Elaborado por: Luis Miguel Valerio González y Oliver Cortés Chavarría
############################################################################
# LIBRERIAS
############################################################################

import tkinter as tk

############################################################################
# CONSTANTES
############################################################################

TITULO_JUEGO="Adivina en qué estoy pensando"

############################################################################
# VARIABLES GLOBALES
############################################################################

juego=[]
juego_en_juego= juego.copy()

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

######################################################
#Funciones para el arbol
######################################################

#atomo
#E: un arbol
#S: booleano
# funcion que indica si es un valor o un subarbol
def atomo(x):
   # return not isinstance (x, list)
    return not type(x) == list

# funcion que retorna la raiz, retorna un valor
#E: arbol
#R: la raiz como un numero
def raiz (arbol):
    if atomo(arbol):
        return arbol
    else:
        return arbol[0]

# funcion que retorna el hijo izquierdo, retorna un arbol
# E: arbol
# S: retorna el hijo izuqierdo
def hijoizq (arbol):
    if atomo(arbol):
        return []
    else:
        return arbol[1]

# funcion que retorna el hijo izquierdo, retorna un arbol
def hijoder (arbol):
    if atomo(arbol):
        return []
    else:
        return arbol[2]
    
######################################################
# Clase Arbol
######################################################
# Un objeto Arbol guarda la estructura de lista de 3 elementos [raiz, hijo izquierdo,
# hijo derecho] y usa las funciones atomo, raiz, hijoizq e hijoder para manejarla.
class Arbol:

    # E: la estructura del arbol como lista de 3 elementos ([] es el arbol vacio)
    def __init__(self, estructura):
        self.estructura = estructura

    # S: el hijo izquierdo como un nuevo objeto Arbol (no modifica el original)
    def izquierdo(self):
        return Arbol(hijoizq(self.estructura))

    # S: el hijo derecho como un nuevo objeto Arbol (no modifica el original)
    def derecho(self):
        return Arbol(hijoder(self.estructura))
    
    def raiz(self):
        if atomo(self.estructura):
            return self.estructura
        else:
            return self.estructura[0]

######################################################################
# INTERFAZ: PANTALLA DE INICIO
######################################################################

#------------------------------------------------------------------------
# iniciar_partida
# Descripción: Botón Iniciar partida. Pendiente: todavía no está la pantalla de juego.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def iniciar_partida():
    frame_menu_inicio.pack_forget()
    var_pregunta.set(juego_en_juego.raiz())
    frame_juego.pack(expand=True,padx=40,pady=40)

#------------------------------------------------------------------------
# cargar_arbol
# Descripción: Botón Cargar árbol desde archivo. Pendiente: todavía no está la carga de archivos.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def cargar_arbol():
    pass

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
# INTERFAZ: Juego
######################################################################

def no():
    global juego_en_juego

#########################
#Cargar archivos y otros
#########################

juego= ["¿Es un animal?","Perro","Computadora"]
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

boton_si=tk.Button(frame_juego,text="Sí",font=("Arial",12,"bold"),fg="white",bg="#24ae69",activeforeground="white",activebackground="#24ae69",relief="flat",pady=6,width=12)
boton_si.grid(row=1,column=0,padx=5)

boton_no=tk.Button(frame_juego,text="No",font=("Arial",12,"bold"),fg="white",bg="#ff4f5e",activeforeground="white",activebackground="#ff4f5e",relief="flat",pady=6,width=12)
boton_no.grid(row=1,column=1,padx=5)

frame_menu_inicio.pack(expand=True,padx=40,pady=40)

root.mainloop()
