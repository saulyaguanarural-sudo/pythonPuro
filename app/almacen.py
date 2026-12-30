import redis
import random
import string
from app.config import REDIS_HOST, REDIS_PORT, REDIS_PASSWORD

cliente = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True,
)

ALFABETO = string.ascii_letters + string.digits


def generar_codigo(longitud=6):
    return "".join(random.choices(ALFABETO, k=longitud))


def guardar_enlace(url_original: str) -> str:
    codigo = generar_codigo()
    while cliente.exists(f"enlace:{codigo}"):
        codigo = generar_codigo()

    cliente.hset(
        f"enlace:{codigo}",
        mapping={"url": url_original, "clics": 0},
    )
    return codigo


def obtener_enlace(codigo: str):
    clave = f"enlace:{codigo}"
    if not cliente.exists(clave):
        return None
    return cliente.hgetall(clave)


def registrar_clic(codigo: str):
    cliente.hincrby(f"enlace:{codigo}", "clics", 1)


def obtener_stats(codigo: str):
    return obtener_enlace(codigo)