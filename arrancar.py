from http.server import ThreadingHTTPServer
from app.manejador import Manejador
from app.config import HOST, PUERTO


def correr_servidor():
    servidor = ThreadingHTTPServer((HOST, PUERTO), Manejador)
    print(f"Servidor corriendo en http://{HOST}:{PUERTO}")
    servidor.serve_forever()


if __name__ == "__main__":
    correr_servidor()