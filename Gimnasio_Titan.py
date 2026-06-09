#Se importan librerias para poder dar una buena visión del código.
import os,time
#Interfaz del Programa
bienvenida =  "¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!"
menu = """*** MENU PRINCIPAL ***
1.- Cupos disponibles.
2.- Realizar reserva.
3.- Cancelar reserva.
4.- Historial de reservas.
5.- Salir"""
#Se inicia con la selección de opciones y sus funciones.
cupos = 75 
contador_registro = 0
contador_cancelar = 0
total_de_cupos = cupos + (contador_registro + contador_cancelar)
registro = []
while True:
    os.system("cls")
    print (bienvenida.center (30),"\n", menu)
    opc = input("Por favor seleccione una de las opciones (1 - 5):\n>")
    if opc == "1":
        os.system("cls")
        print (f"Cantidad de cupos disponibles: {total_de_cupos} disponibles")
        time.sleep(4)
    elif opc == "2":
        os.system("cls")
        print (f"===Cupos Disponibles:  {total_de_cupos}===")
        reservas = int(input("¿Cuantas reservas desea realizar?\n>"))
        registro.append(reservas)
        contador_registro += 1
        os.system("cls")
        print ("Guardado...")
        time.sleep(2)
    elif opc == "3":
        if contador_registro == 0:
            print("Aun no haz realizado ningúna reserva.")
            time.sleep(2)
        else:
            os.system("cls")
            print (f"===Cupos usados: {registro[0]}===")
            cancelado = int(input("Ingrese cantidad de reservas a cancelar:\n>"))
            contador_cancelar += 1
            time.sleep(5)
    elif opc == "4":
        print("Operaciones registradas: ")
    elif opc == "5":
        break
    else:
        print ("¡ERROR! Por favor ingrese una de las opciones señaladas.")
        time.sleep(2)
os.system("cls")
print ( "Gracias por utilizar nuestro software, hasta la próxima.")
time.sleep(2)