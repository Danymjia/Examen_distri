from xmlrpc.server import SimpleXMLRPCServer

peliculas = []

def listar_peliculas():
    return peliculas

def crear_pelicula(nombre, genero):
    nuevo_id = len(peliculas) + 1
    nueva_pelicula = {"id": nuevo_id, "nombre": nombre, "genero": genero}
    peliculas.append(nueva_pelicula)
    return True

def actualizar_pelicula(id, nombre, genero):
    for pelicula in peliculas:
        if pelicula["id"] == id:
            pelicula["nombre"] = nombre
            pelicula["genero"] = genero
            return True
    return False

def eliminar_pelicula(id):
    for i, pelicula in enumerate(peliculas):
        if pelicula["id"] == id:
            peliculas.pop(i)
            return True
    return False


server = SimpleXMLRPCServer(("0.0.0.0", 8000))
print("Servidor en el puerto 8000...")

server.register_function(listar_peliculas, "listar_peliculas")
server.register_function(crear_pelicula, "crear_pelicula")
server.register_function(actualizar_pelicula, "actualizar_pelicula")
server.register_function(eliminar_pelicula, "eliminar_pelicula")

server.serve_forever()


