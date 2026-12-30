import os

HOST = os.getenv("HOST", "0.0.0.0")
PUERTO = int(os.getenv("PORT", "8000"))

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", None)