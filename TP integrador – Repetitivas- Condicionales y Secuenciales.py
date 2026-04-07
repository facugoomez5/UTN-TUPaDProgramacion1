'''
Ejercicio 1— “Caja del Kiosco”
'''
nombre = input("Ingrese su nombre: ")
while not nombre.isalpha() or nombre == "":
    print("Error: El nombre debe contener solo letras y no estar vacio.")
    nombre = input("Ingrese su nombre: ")

cantidadProductos = input("ingrese la cantidad de productos: ")
while not cantidadProductos.isdigit() or int(cantidadProductos) <= 0:
    print("Error: La cantidad de productos debe ser un número entero positivo.")
    cantidadProductos = input("ingrese la cantidad de productos: ")

totalSinDescuento = 0
totalDescuento = 0
productos = ''
for i in range(int(cantidadProductos)):
    producto = input(f"Ingrese el precio del producto {i+1}: ")
    while not producto.isdigit() or int(producto) <= 0:
        print("Error: El precio del producto debe ser un numero entero positivo.")
        producto = input(f"Ingrese el precio del producto {i+1}: ")
    descuento = input("ingrese si tiene descuento (si(s)/no(n)): ")
    while descuento not in ['s', 'n','S','N']:
        print("Error: Debe ingresar 's' para si o 'n' para no.")
        descuento = input("ingrese si tiene descuento (si(s)/no(n)): ")
    totalSinDescuento += int(producto)
    if descuento.lower() == 's':
        totalDescuento += int(producto) * 0.10
    productos += f"producto {i+1} - precio: ${int(producto)} Descuento (s/n): {descuento}\n"

print(f"Nombre del cliente: {nombre}")
print(f"cantidad de productos: {cantidadProductos}")
print(productos)
"\n"
print(f"Total sin descuento: ${totalSinDescuento}")
descuentoTotal = totalSinDescuento - totalDescuento
print(f"Total con descuento: ${descuentoTotal}")
print(f"Ahorro: ${totalDescuento}")
promedio = totalSinDescuento / int(cantidadProductos)
print(f"Promedio por producto: ${promedio:.2f}")


'''
Ejercicio 2 — “Acceso al Campus y Menú Seguro”
'''
usuario = "alumno"
clave = "python123"
intentos = 0

while intentos != 3:
    ingreso_usuario = input("Ingrese su usuario: ")
    ingreso_clave = input("Ingrese su clave: ")
    if ingreso_usuario == usuario and ingreso_clave == clave:
        print("Acceso concedido. Bienvenido al campus.")
        print("\n")
        break
    else:
        print(f"Usuario {ingreso_clave}. \nClave {ingreso_clave}.")
        print("Usuario o clave incorrectos. Intente nuevamente.")
        print(f"Intentos restantes: {2 - intentos}")
        print("\n")
        intentos += 1
if intentos < 3:
    print("Acceso al menú seguro concedido.")
    opcion = input("Ingrese una opción (1-4): \n1. Ver estado de inscripción \n2. Cambiar clave \n3. Mostrar mensaje motivacional \n4. Salir: ")
    print("\n")      
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
        print("Error: Debe ingresar un número entre 1 y 4.")
        opcion = input("Ingrese una opción (1-4): \n1. Ver estado de inscripción \n2. Cambiar clave \n3. Mostrar mensaje motivacional \n4. Salir: ")
        print("\n")
    while opcion != 4:
        if opcion == 1:
            print("Estado de inscripción: Inscrito.")
        elif opcion == 2:
            nueva_clave = input("Ingrese su nueva clave: ")
            while len(nueva_clave) < 6: 
                print("Error: La clave debe tener al menos 6 caracteres.")
                nueva_clave = input("Ingrese su nueva clave: ")
            clave = nueva_clave
            print("Clave cambiada exitosamente.")
        elif opcion == 3:
            print("Mensaje motivacional: ¡El que para pierde!")
        opcion = int(input("Ingrese una opción (1-4): \n1. Ver estado de inscripción \n2. Cambiar clave \n3. Mostrar mensaje motivacional \n4. Salir: "))
        print("\n")
    print("Gracias por usar el menú seguro. ¡Hasta luego!")


"""
Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

"""
lunes = 4
martes = 3
lunes1 = ""
lunes2 = ""
lunes3 = "" 
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

nombreOperador = input("Ingrese el nombre del operador: ")
print("\n")
while not nombreOperador.isalpha() or nombreOperador == "":
    print("Error: El nombre del operador debe contener solo letras y no estar vacio.")
    nombreOperador = input("Ingrese el nombre del operador: ")
print("\n")
opcion = input("Ingrese una opción (1-5): \n1. Reservar turno \n2. Cancelar turno \n3. Ver agenda del día \n4. Ver resumen general \n5. Salir: ")
print("\n")      
while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:   
    print("Error: Debe ingresar un número entre 1 y 5.")
    opcion = input("Ingrese una opción (1-5): \n1. Reservar turno \n2. Cancelar turno \n3. Ver agenda del día \n4. Ver resumen general \n5. Salir: ")
    print("\n")
while opcion != "5":
    if opcion == "1":
        reservaDia = input("Ingrese el día para reservar el turno (lunes(1)/martes(2)): ")
        while reservaDia not in ["1", "2"]:
            print("Error: Debe ingresar '1' para lunes o '2' para martes.")
            reservaDia = input("Ingrese el día para reservar el turno (lunes(1)/martes(2)): ")
        if reservaDia == "1" and lunes > 0:
            reservaNombre = input("Ingrese el nombre para la reserva: ")
            while not reservaNombre.isalpha() or reservaNombre == "":
                print("Error: El nombre debe contener solo letras y no estar vacio.")
                reservaNombre = input("Ingrese el nombre para la reserva: ")
            if reservaNombre != lunes1 and reservaNombre != lunes2 and reservaNombre != lunes3 and reservaNombre != lunes4:
                if lunes1 == "":
                    lunes1 = reservaNombre
                elif lunes2 == "":
                    lunes2 = reservaNombre
                elif lunes3 == "":
                    lunes3 = reservaNombre
                else:
                    lunes4 = reservaNombre
                print("Turno reservado para el lunes.")
                lunes -= 1
            else:
                print("Error: El nombre ya tiene un turno reservado para el lunes.")
        elif reservaDia == "2" and martes > 0:
            reservaNombre = input("Ingrese el nombre para la reserva: ")
            while not reservaNombre.isalpha() or reservaNombre == "":
                print("Error: El nombre debe contener solo letras y no estar vacio.")
                reservaNombre = input("Ingrese el nombre para la reserva: ")
            if reservaNombre != martes1 and reservaNombre != martes2 and reservaNombre != martes3:
                if martes1 == "":
                    martes1 = reservaNombre
                elif martes2 == "":
                    martes2 = reservaNombre
                else:
                    martes3 = reservaNombre
                print("Turno reservado para el martes.")
                martes -= 1
            else:
                print("Error: El nombre ya tiene un turno reservado para el martes.")
        else:
            print("No hay turnos disponibles para esta semana.")
    elif opcion == "2":
        dia_cancelar = input("Ingrese el día del turno a cancelar (lunes(1)/martes(2)): ")
        while dia_cancelar not in ["1", "2"]:
            print("Error: Debe ingresar '1' para lunes o '2' para martes.")
            dia_cancelar = input("Ingrese el día del turno a cancelar (lunes(1)/martes(2)): ")
        if dia_cancelar == "1" and lunes < 4:
            nombreCancelar = input("Ingrese el nombre del turno a cancelar: ")
            while not nombreCancelar.isalpha() or nombreCancelar == "":
                print("Error: El nombre debe contener solo letras y no estar vacio.")
                nombreCancelar = input("Ingrese el nombre del turno a cancelar: ")
            if nombreCancelar == lunes1:
                lunes1 = ""
                lunes += 1
                print("Turno cancelado para el lunes.")
            elif nombreCancelar == lunes2:
                lunes2 = ""
                lunes += 1
                print("Turno cancelado para el lunes.")
            elif nombreCancelar == lunes3:
                lunes3 = ""
                lunes += 1
                print("Turno cancelado para el lunes.")
            elif nombreCancelar == lunes4:
                lunes4 = ""
                lunes += 1
                print("Turno cancelado para el lunes.")
            else:                
                print("Error: No se encontró un turno reservado con ese nombre para el lunes.")
        elif dia_cancelar == "2" and martes < 3:
            nombreCancelar = input("Ingrese el nombre del turno a cancelar: ")
            while not nombreCancelar.isalpha() or nombreCancelar == "":
                print("Error: El nombre debe contener solo letras y no estar vacio.")
                nombreCancelar = input("Ingrese el nombre del turno a cancelar: ")
            if nombreCancelar == martes1:
                martes1 = ""
                martes += 1
                print("Turno cancelado para el martes.")
            elif nombreCancelar == martes2:
                martes2 = ""
                martes += 1
                print("Turno cancelado para el martes.")
            elif nombreCancelar == martes3:
                martes3 = ""
                martes += 1
                print("Turno cancelado para el martes.")
            else:
                print("Error: No se encontró un turno reservado con ese nombre para el martes.")
            
        else:
            print("No hay turnos reservados para ese dia.")
    elif opcion == "3":
        if lunes1 == "":
            lunes1 = "Libre"
        if lunes2 == "":
            lunes2 = "Libre"
        if lunes3 == "":
            lunes3 = "Libre"
        if lunes4 == "":
            lunes4 = "Libre"
        if martes1 == "":
            martes1 = "Libre"
        if martes2 == "":
            martes2 = "Libre"
        if martes3 == "":
            martes3 = "Libre"
        print(f"Agenda del día:\nLunes: {lunes1}, {lunes2}, {lunes3}, {lunes4}\nMartes: {martes1}, {martes2}, {martes3}")
        if lunes1 == "Libre":
            lunes1 = ""
        if lunes2 == "Libre":
            lunes2 = ""
        if lunes3 == "Libre":
            lunes3 = ""
        if lunes4 == "Libre":
            lunes4 = ""
        if martes1 == "Libre":
            martes1 = ""
        if martes2 == "Libre":
            martes2 = ""
        if martes3 == "Libre":
            martes3 = ""
    elif opcion == "4":
        print("Turnos reservados para el lunes:")
        if lunes1:
            print(f"  - {lunes1}")
        if lunes2:
            print(f"  - {lunes2}")
        if lunes3:
            print(f"  - {lunes3}")
        if lunes4:
            print(f"  - {lunes4}")
        print("Turnos reservados para el martes:")
        if martes1:
            print(f"  - {martes1}")
        if martes2:
            print(f"  - {martes2}")
        if martes3:
            print(f"  - {martes3}")
        if lunes > martes:
            print("Quedan más turnos disponibles para el lunes.")
        elif martes > lunes:
            print("Quedan más turnos disponibles para el martes.")
        else:
            print("Quedan la misma cantidad de turnos disponibles para el lunes y el martes.")
        
    opcion = input("Ingrese una opción (1-5): \n1. Reservar turno \n2. Cancelar turno \n3. Ver agenda del día \n4. Ver resumen general \n5. Salir: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:   
        print("Error: Debe ingresar un número entre 1 y 5.")
        opcion = input("Ingrese una opción (1-5): \n1. Reservar turno \n2. Cancelar turno \n3. Ver agenda del día \n4. Ver resumen general \n5. Salir: ")
    print("\n")


"""
Ejercicio 4 — “Escape Room: La Bóveda”
"""
energia = 100
tiempo = 12
cerradurasAbiertas = 0
alarma = False
codigoParcial = ""
forzarCerradura = 0

nombreAgente = input("Ingrese su nombre de agente: ")
while not nombreAgente.isalpha() or nombreAgente == "":
    print("Error: El nombre de agente debe contener solo letras y no estar vacio.")
    nombreAgente = input("Ingrese su nombre de agente: ")
opcion = input("bienvenido al menu elija su opcion: \n1) Forzar cerradura\n2) Hackear panel\n3) Descansar\n")
while opcion not in ["1", "2", "3"]:
    print("Opción inválida. Por favor, elija 1, 2 o 3.")
    opcion = input("bienvenido al menu elija su opcion: \n1) Forzar cerradura\n2) Hackear panel\n3) Descansar\n")
while cerradurasAbiertas < 3 and energia > 0 and tiempo > 0 and not alarma:

    if alarma and tiempo <= 3:
        print("Sistema bloqueado. No pudiste escapar de la boveda")
        break

    if cerradurasAbiertas >= 3:
        print("¡Felicidades! Has abierto las 3 cerraduras y escapado de la bóveda.")
        break

    if energia <= 0 or tiempo <= 0:
        print("Has agotado tus recursos. No pudiste escapar de la boveda.")
        break
    
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        if forzarCerradura < 3:
            if energia < 40:
                print("Riesgo de alarma. Forzar esta cerradura podría activar la alarma.")
                numero = input("Ingrese un número del 1 al 3 para intentar forzar la cerradura: ")
                while numero not in ["1", "2", "3"]:
                    print("Número inválido. Por favor, ingrese 1, 2 o 3.")
                    numero = input("Ingrese un número del 1 al 3 para intentar forzar la cerradura: ")
                if numero != "3":
                    print("Has forzado la cerradura sin activar la alarma.")
                    cerradurasAbiertas += 1
                else:
                    print("Has forzado la cerradura pero has activado la alarma.")
                    cerradurasAbiertas += 1
                    alarma = True
            else:
                print("Has forzado la cerradura sin activar la alarma.")
                cerradurasAbiertas += 1

            print(f"Cerradura forzada.\nCerraduras abiertas: {cerradurasAbiertas}. Energía: {energia}. Tiempo: {tiempo}.")
            forzarCerradura += 1
        else:
            print("Has forzado demasiadas cerraduras seguidas. La alarma se ha activado.")
            alarma = True


    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        for i in range(4):
            codigoParcial += "A"
            print(f"Paso {i+1}/4: Hackeando... Código parcial: {codigoParcial}.")
        if len(codigoParcial) >= 8:
            print("¡Has hackeado el panel y encontrado el código para abrir una cerradura!")
            cerradurasAbiertas += 1
        print(f"Panel hackeado. Energía: {energia}. Tiempo: {tiempo}.")
        forzarCerradura = 0


    elif opcion == "3":
        if not alarma:
            energia += 15
            tiempo -= 1
            print(f"Descansando... Energía recuperada. Energía: {energia}. Tiempo: {tiempo}.")
        else:
            energia += 5
            tiempo -= 1
            print(f"Descansando... Energía recuperada. Energía: {energia}. Tiempo: {tiempo}.")
        forzarCerradura = 0
    
    opcion = input("Elige tu próxima acción: \n1) Forzar cerradura\n2) Hackear panel\n3) Descansar\n")
    while opcion not in ["1", "2", "3"]:
        print("Opción inválida. Por favor, elija 1, 2 o 3.")
        opcion = input("Elige tu próxima acción: \n1) Forzar cerradura\n2) Hackear panel\n3) Descansar\n")

"""
Ejercicio 5 — “Escape Room:"La Arena del Gladiador" 
"""


while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras.")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
turno_jugador = True

danio_jugador = 15
danio_enemigo = 12

print("\n--- INICIO DEL COMBATE ---")

while vida_jugador > 0 and vida_enemigo > 0:

    if turno_jugador:
        print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        while True:
            opcion = input("Opción: ")
            if opcion.isdigit():
                opcion = int(opcion)
                if opcion in [1, 2, 3]:
                    break
            print("Error: Ingrese un número válido.")

        if opcion == 1:
            if vida_enemigo < 20:
                danio = danio_jugador * 1.5
            else:
                danio = danio_jugador

            vida_enemigo -= int(danio)
            print(f"¡Atacaste al enemigo por {int(danio)} puntos de daño!")

        elif opcion == 2:
            print(">> Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("Te curaste 30 HP")
            else:
                print("No quedan pociones!")

        turno_jugador = False

    else:
        vida_jugador -= danio_enemigo
        print(f">> El enemigo te atacó por {danio_enemigo} puntos de daño!")
        turno_jugador = True

if vida_jugador > 0:
    print(f"\nVICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")