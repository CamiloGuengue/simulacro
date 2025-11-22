import csv
def login_admin():
    intentos = 0
    inicio_sesion = "off"
    while intentos<3:
        print(intentos)
        usuario_ingreso = input("ingrese su usuario: ")
        contrasena_ingreso = int(input("ingrese su contraseña:  "))

        with open('usuarios.csv', mode='r',newline='') as usuarios:
            lector = csv.DictReader(usuarios)
            for i in lector:
                lista = i
                variable_admin = (lista['rol'])
                if variable_admin == "admin":
                    variable_usario = i['usuario']
                    variable_contrasena = i['contrasena']         


        if usuario_ingreso == variable_usario:
            print("cuenta encontrada")
            if contrasena_ingreso == int(variable_contrasena):
                print("login exitoso")
                inicio_sesion = "on"
                return inicio_sesion
                
        else:
            print("contraseña erronea")
            intentos = intentos + 1
    else:
        print("usuario no admin")
        intentos = intentos + 1

def gestion_equipos():

    with open('equipos.csv',mode='r',newline='') as equipos:
        lector = csv.DictReader(equipos)
        for i in lector:
            print(i)

def gestion_prestamos():
    with open("prestamos.csv", mode='r',newline='') as prestamos:
        lector = csv.DictReader(prestamos)
        for i in lector:
            print(i)