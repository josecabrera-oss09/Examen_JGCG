import mysql.connector 

# Conexion a la base de datos
conexion = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123456789",
    database = "restaurante_db"
)

cursor = conexion.cursor()
print("Bienvenido al sistema 'MENU DE RESTAURANTE'")

# Iniciamos el bucle del menu
while True:
    print("======= MENU =======")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menú actual")
    print("4. Salir")
    # Solicitamos la opcion al usuario
    op = int(input("Ingrese una opcion: "))

    # Validamos la primera ingresada "Agregar plato"
    if op == 1:
        # Agregar un plato
        plato = input(">. Ingrese el nombre del plato: ").strip()
        if plato:
            # Agregamos el plato a la base de datos
            sql = ("INSERT INTO platos (nombre) VALUES (%s)")
            values = (plato)
            cursor.execute(sql, values) 
            conexion.commit()
            print(f">. Plato {plato} agregado exitosamente.")
    # Validamos la segunda opcion "Eliminar plato"
    elif op == 2:
        # Ingresamos el nombre del plato a eliminar
        plato = input(">. Ingrese el nombre del plato a eliminar: ").strip()
        if plato:
            # Eliminamos el plato de la base de datos
            sql = ("DELETE FROM platos WHERE nombre = %s")
            values = (plato)
            cursor.execute(sql, values) 
            conexion.commit()
            print(f">. Plato {plato} eliminado exitosamente.")  
    # Validamos la tercera opcion "Ver catalogo"
    elif op == 3:
        cursor.execute("SELECT id, nombre FROM platos")
        platos = cursor.fetchall()
        if len(platos) == 0:
            print(">. Primero debe ingresar platos")
        else:
            print("===== MENÚ DEL RESTAURANTE =====")
            for plato in platos:
                print(f"Plato {platos[0]}. plato{platos[1]}")
    # Validamos la cuarta opcion "Salir del programa"
    elif op == 4:
        print(">. Gracias por utilizar el menu restaurante")
        break;
    else:
        print(">. La opcion ingresada no es correcta")
cursor.closed()
conexion.closed()