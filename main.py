import csv
from servicios import login_admin,gestion_equipos,gestion_prestamos
ingreso = True
encontrado = False
encontrado2 = True
intento = 0
cuenta_tiempo_real = []
while ingreso:
    ingreso_usuario = input("ingrese su usuario: ")
    ingreso_contrasena = input("ingrese su contraseña:  ")
    sesion_iniciada = False
    with open('usuarios.csv', mode='r',newline='') as usuarios:
        lector = csv.DictReader(usuarios)
        for i in lector:
            lista = i
            usuario_interno = lista['usuario']
            if usuario_interno == ingreso_usuario:
                encontrado = True
                encontrado2 = False
                contrasena_interna = lista['contrasena']
                if contrasena_interna == ingreso_contrasena:
                    print("login exitoso")
                    cuenta_tiempo_real= lista
                    encontrado2 = True
                    ingreso = False
                    sesion_iniciada = True
                    break
        if not encontrado2:
            intento = intento + 1
            print("contraseña erronea")
        if not encontrado:
            intento = intento + 1
            print("usuario no existe")
        if intento>2:
            ingreso = False
            
    
print(cuenta_tiempo_real)               
while sesion_iniciada:
    print("1.iniciar sesion admin")
    print("2.Gestionar Equipos")
    print("3.Registrar solicitud prestamo")
    print("4.tiempo maximo prestamo")
    print("4.Devoluciones y retrasos")
    print("5.Exportar CSV")
    print("6.Salir")
    menu = int(input("ingrese una opcion:  "))

    # match (menu):
    #     case 1:
    #         admin = login_admin()
    #         if admin:
    #             administrador = 1
    #         else:
    #             administrador = 0
    #     case 2:
    #         gestion_equipos()
    #     case 3:
    #         gestion_prestamos()
    #     case 4:
    #         dias = int(input("cuantos dias vas a usar el equipo: "))
    #     case 6:
    #         exit()
    #     case _:
    #         print("")
    #         print("ingrese un codigo valido ")
    #         print("")

