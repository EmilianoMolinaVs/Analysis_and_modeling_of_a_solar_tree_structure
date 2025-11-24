#   INTERFAZ GRÁFICA. SIN OBJETOS


from tkinter import *
#from tkinter import ttk
#from Mexicano import *
from tkinter import messagebox
import tkinter

ventana = Tk()

# --- Encabezado ---
        
ventana.title('Análisis Energético')
ventana.iconbitmap("Logo upiita oro.ico")
ventana.resizable(False,False)
ventana.geometry("550x270")
ventana.config(background="#FFFFFF")

Label(ventana,text="INSTITUTO POLITÉCNICO",bg='#FFFFFF',fg ='#922b21',
              font=("Courier New",18)).place(x=100,y=0)
Label(ventana,text="NACIONAL",bg='#FFFFFF',fg ='#922b21',
              font=("Courier New",18)).place(x=190,y=25)

Label(ventana,text="Unidad Profesional Interdisciplinaria",bg='#FFFFFF',
              font=("Courier New",10)).place(x=100,y=60)
Label(ventana,text="en Ingeniería y Tecnologías Avanzadas",bg='#FFFFFF',
              font=("Courier New",10)).place(x=100,y=75)

LogoIPN = PhotoImage(file='IPN.png')
Label(ventana, image=LogoIPN).place(x=0,y=0)

LogoUPIITA = PhotoImage(file='UPIITA.png')
Label(ventana, image=LogoUPIITA).place(x=420,y=0) 




# --- Cuerpo de la ventana de usuario ---

marco_1 = LabelFrame(ventana, text="Ubicación del Sol", bg="#FFFFFF", padx=10, pady=10)
marco_1.place(x=20,y=120) #Se le da unos márgenes en la ventana

Label(marco_1,text="Coordenada en X: ", bg='#FFFFFF').grid(row=6,column=1)
CoordenadaX = DoubleVar()
entryX = Entry(marco_1,textvariable=CoordenadaX,bg="#F0F0F0")
entryX.grid(row=6, column=2)
       
Label(marco_1,text="Coordenada en Y: ",bg='#FFFFFF').grid(row=7,column=1)
CoordenadaY = DoubleVar()
entryY = Entry(marco_1,textvariable=CoordenadaY,bg="#F0F0F0")
entryY.grid(row=7, column=2)

Label(marco_1,text="Coordenada en Z: ",bg='#FFFFFF').grid(row=8,column=1)
CoordenadaZ = DoubleVar()
entryZ = Entry(marco_1,textvariable=CoordenadaZ,bg="#F0F0F0")
entryZ.grid(row=8, column=2)
        

marco_2 = LabelFrame(ventana, text="Características Geométricas", bg="#FFFFFF", padx=10, pady=10)
marco_2.place(x=290,y=120) #Se le da unos márgenes en la ventana

Label(marco_2,text="Curvatura: ",bg='#FFFFFF').grid(row=6,column=3)
varCurvatura = DoubleVar()
entryCurvatura = Entry(marco_2,textvariable=varCurvatura,bg="#F0F0F0")
entryCurvatura.grid(row=6, column=4)
        
Label(marco_2,text="Extensión: ",bg='#FFFFFF').grid(row=7,column=3)
varExtension = DoubleVar()
entryExtension = Entry(marco_2,textvariable=varExtension,bg="#F0F0F0")
entryExtension.grid(row=7, column=4)
        
Label(marco_2,text="Muestreo: ",bg='#FFFFFF').grid(row=8,column=3)
varMuestreo= DoubleVar()
entryMuestreo = Entry(marco_2,textvariable=varMuestreo,bg="#F0F0F0")
entryMuestreo.grid(row=8, column=4)


# --- Funciones Asignadas a los Botones ---
# Restricciones:
# 1. El valor de la coordenada en Z > 0 
# 2. El valor de la curvatura < 0
# 3. El muestreo => 0
# 4. La extensión => 0


def Grafica():

    if CoordenadaZ.get()<=0:
        messagebox.showwarning(message="La coordenada en Z debe ser mayor a 0", 
                            title="Aviso")

    if varCurvatura.get()>=0:
        messagebox.showwarning(message="La curvatura debe ser menor a 0", 
                            title="Aviso")
    
    if varMuestreo.get()<=0:
        messagebox.showwarning(message="La frecuencia de muestreo debe ser mayor a 0", 
                            title="Aviso")
    
    if varExtension.get()<=0:
        messagebox.showwarning(message="La extensión de la hoja debe ser mayor a 0", 
                            title="Aviso")      
        
    else:
        print("Gráfica de la Hoja")








def Mapa():
    ask = messagebox.askyesno(message="Antes de generar el mapa de calor, asegurese de obtener la gráfica de la hoja. ¿Desea continuar?"
                              , title="Advertencia")
    
    if ask == True:
        print("Mapa de Calor!")
        
        

# --- Botones ---

Grafica = Button(ventana, text="Generar Gráfica", bg="#F5B7B1", command=Grafica)
Grafica.place(x=100,y=230)

Mapa = Button(ventana, text="Generar Mapa de Calor", bg="#F5B7B1", command=Mapa)
Mapa.place(x=330,y=230)




ventana.mainloop()




