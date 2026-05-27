import xmlrpc.client

def menu():
    cliente = xmlrpc.client.ServerProxy("http://server:8000")

    while True:
        print("\n--- MENU   ---")
        print("1. Listar peliculas")
        print("2. Crear pelicula")
        print("3. Actualizar peliculas")
        print("4. Eliminar peliculas")
        print("5. Salir")
        
        opcion = input("Seleccione una opcion: ")

        if opcion == '5':
            break

        try:
            if opcion in ['1', '2', '3', '4']:
                if opcion == '1':
                    print("--- Listar Peliculas ---")
                    print("Lista de Peliculas")
                    peliculas = cliente.listar_peliculas()
                    for pelicula in peliculas:
                        print(f"ID: {pelicula['id']},\nNombre: {pelicula['nombre']},\nGenero: {pelicula['genero']}")
                elif opcion == '2':
                    print("--- Crear Pelicula ---")
                    nombre = input("Ingrese el nombre de la pelicula: ")
                    genero = input("Ingrese el genero de la pelicula: ")
                    if cliente.crear_pelicula(nombre, genero):
                        print("Pelicula creada exitosamente.")
                    else:
                        print("Error")
                elif opcion == '3':
                    print("-- Actualizar Pelicula --")
                    id = int(input("Ingrese el ID de la pelicula a actualizar: "))
                    nombre = input("Ingrese el nuevo nombre de la pelicula: ")
                    genero = input("Ingrese el nuevo genero de la pelicula: ")
                    if cliente.actualizar_pelicula(id, nombre, genero):
                        print("Pelicula actualizada exitosamente.")
                    else:
                        print("Error al actualizar la pelicula.")
                elif opcion == '4':
                    print("-- Eliminar Pelicula --")
                    id = int(input("Ingrese el ID de la pelicula a eliminar: "))
                    if cliente.eliminar_pelicula(id):
                        print("Pelicula eliminada exitosamente.")
                    else:
                        print("Error al eliminar la pelicula.")
            else:
                print("Opción no válida.")
        except Exception as e:
            print(f"Error: {e}")

menu()