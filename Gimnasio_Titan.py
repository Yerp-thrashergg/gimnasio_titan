import os
import time
# Variables y Contadores iniciales
cupos_disponibles = 75
MAX_CUPOS = 75
historial_reservas = 0  # Contador separado solicitado para la Opción 4
# Lista para almacenar el registro de la sesión y cumplir con el requerimiento de listas
lista_movimientos = []

print("Bienvenida")
print("¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!\n")
time.sleep(2)
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*** MENU PRINCIPAL ***")
    print("1.- Cupos disponibles.")
    print("2.- Realizar reserva.")
    print("3.- Cancelar reserva.")
    print("4.- Historial de reservas.")
    print("5.- Salir")
    
    # Bloque try-except para el control de errores en la entrada del menú
    try:
        opcion = int(input("\nSeleccione una opción (1-5):\n> "))
    except ValueError:
        print("\nError: Por favor, ingrese un número entero válido.")
        time.sleep(2)
        continue
    if opcion == 1:
        print("\n--- Cupos Disponibles ---")
        print(f"Cantidad de cupos disponibles en el gimnasio: {cupos_disponibles}")
        input("\nPresione Enter para volver al menú...")
    # Funcionalidad 2: Realizar reserva (Matricular)
    elif opcion == 2:
        print("\n--- Realizar Reserva (Matricular) ---")
        print(f"Cupos disponibles actuales: {cupos_disponibles}")
        # Validación de suficiencia de capacidad antes de solicitar datos
        if cupos_disponibles == 0:
            print("Lo sentimos, no hay cupos suficientes disponibles (Capacidad al máximo).")
            input("\nPresione Enter para volver al menú...")
            continue
        try:
            cantidad_reserva = int(input("Ingrese la cantidad de cupos a reservar en el gimnasio: "))
            # Validaciones solicitadas
            if cantidad_reserva <= 0:
                print("Error: No puede ser menor o igual a 0.")
            elif cantidad_reserva > cupos_disponibles:
                print("Error: No hay suficientes cupos. No debe sobrepasar el cupo disponible.")
            else:
                # Actualización de valores y contadores
                cupos_disponibles -= cantidad_reserva
                historial_reservas += cantidad_reserva  # El historial aumenta
                lista_movimientos.append(f"Reserva realizada: -{cantidad_reserva} cupos")
                print(f"¡Reserva realizada con éxito! Se han reservado {cantidad_reserva} cupos.")
        except ValueError:
            print("Error: Debe ingresar un valor numérico entero.")
        input("\nPresione Enter para volver al menú...")
    elif opcion == 3:
        print("\n--- Cancelar Reserva (Dar de Baja) ---")
        try:
            cantidad_cancelar = int(input("Ingrese la cantidad de cupos a cancelar: "))
            if cantidad_cancelar <= 0:
                print("Error: Sea mayor a 0.")
            elif cupos_disponibles + cantidad_cancelar > MAX_CUPOS:
                print(f"Error: No supere la cantidad máxima de cupos del gimnasio ({MAX_CUPOS} cupos).")
            elif cantidad_cancelar > historial_reservas:
                print(f"Error: No puede cancelar más cupos de los que ha reservado en esta sesión ({historial_reservas}).")
            else:
                cupos_disponibles += cantidad_cancelar
                historial_reservas -= cantidad_cancelar
                lista_movimientos.append(f"Cancelación realizada: +{cantidad_cancelar} cupos")
                print(f"¡Cancelación realizada con éxito! Se han liberado {cantidad_cancelar} cupos.")
        except ValueError:
            print("Error: Debe ingresar un valor numérico entero.")
        input("\nPresione Enter para volver al menú...")
    elif opcion == 4:
        print("\n--- Historial de Reservas ---")
        print(f"Total de reservas realizadas durante la sesión (contador separado): {historial_reservas}")
        print("\nDetalle cronológico de movimientos:")
        
        if not lista_movimientos:
            print("- No se registran movimientos en esta sesión.")
        else:
            for movimiento in lista_movimientos:
                print(f"  * {movimiento}")
                
        input("\nPresione Enter para volver al menú...")
    elif opcion == 5:
        print("\nGracias por utilizar nuestro software, hasta la próxima.")
        time.sleep(2)
        break
    else:
        print("\nError: Opción no válida. Elija un número entre 1 y 5.")
        time.sleep(2)