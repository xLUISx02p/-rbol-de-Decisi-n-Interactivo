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

    # E: la estructura del arbol como lista de 3 elementos ([] es el arbol vacio)
    def __init__(self, estructura):
        self.estructura = estructura

    # S: True si la estructura representa un valor, False si representa un subarbol.
    def atomo(self):
        return not type(self.estructura) == list

    # S: la raiz del arbol.
    def raiz(self):
        if self.atomo():
            return self.estructura
        if len(self.estructura) == 0:
            return []
        return self.estructura[0]

    # S: la estructura del hijo izquierdo.
    def hijoizq(self):
        if self.atomo() or len(self.estructura) < 2:
            return []
        return self.estructura[1]

    # S: la estructura del hijo derecho.
    def hijoder(self):
        if self.atomo() or len(self.estructura) < 3:
            return []
        return self.estructura[2]

    # S: el hijo izquierdo como un nuevo objeto Arbol (no modifica el original)
    def izquierdo(self):
        return Arbol(self.hijoizq())

    # S: el hijo derecho como un nuevo objeto Arbol (no modifica el original)
    def derecho(self):
        return Arbol(self.hijoder())
    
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
    global juego,juego_en_juego,adivino,camino
    adivino=""
    camino=[]
    juego_en_juego=Arbol(juego.copy())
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
# Descripción: Botón Sí de la última pregunta. Pendiente.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def si2():
    global adivino,pregunta_nueva,respuesta_nueva,juego
    juego= Arbol(juego.copy()).anhadir_elementos(pregunta_nueva,respuesta_nueva,adivino,True)
    frame_entradas.pack_forget()
    frame_menu_inicio.pack(expand=True,padx=40,pady=40)
    print(juego)
    

#------------------------------------------------------------------------
# no2
# Descripción: Botón No de la última pregunta. Pendiente.
# E: Ninguna.
# S: Ninguna.
#------------------------------------------------------------------------
def no2():
    global adivino,pregunta_nueva,respuesta_nueva,juego
    juego= Arbol(juego.copy()).anhadir_elementos(pregunta_nueva,respuesta_nueva,adivino,False)
    frame_entradas.pack_forget()
    frame_menu_inicio.pack(expand=True,padx=40,pady=40)
    print(juego)

######################################################################
# INTERFAZ: Juego
######################################################################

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
               
def si():
    global juego_en_juego,adivino,camino
    rama_izquierda= juego_en_juego.izquierdo()
    if isinstance(rama_izquierda.estructura,str):
        var_pregunta.set(f"¿Estabas pensando en {rama_izquierda.estructura}?")
        adivino= rama_izquierda.estructura
        juego_en_juego= rama_izquierda
    elif rama_izquierda.estructura==[]:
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
