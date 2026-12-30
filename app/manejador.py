import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse
from app import almacen


class Manejador(BaseHTTPRequestHandler):

    def _responder(self, status: int, cuerpo: dict):
        data = json.dumps(cuerpo).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _leer_body(self):
        largo = int(self.headers.get("Content-Length", 0))
        if largo == 0:
            return {}
        crudo = self.rfile.read(largo)
        try:
            return json.loads(crudo)
        except json.JSONDecodeError:
            return None

    # --- Enrutamiento manual ---

    def do_GET(self):
        ruta = urlparse(self.path).path
        partes = [p for p in ruta.split("/") if p]

        if ruta == "/":
            return self._responder(200, {"status": "ok", "servicio": "acortador-demo"})

        if len(partes) == 2 and partes[0] == "r":
            codigo = partes[1]
            enlace = almacen.obtener_enlace(codigo)
            if enlace is None:
                return self._responder(404, {"error": "Enlace no encontrado"})
            almacen.registrar_clic(codigo)
            self.send_response(302)
            self.send_header("Location", enlace["url"])
            self.end_headers()
            return

        if len(partes) == 3 and partes[0] == "enlaces" and partes[2] == "stats":
            codigo = partes[1]
            stats = almacen.obtener_stats(codigo)
            if stats is None:
                return self._responder(404, {"error": "Enlace no encontrado"})
            return self._responder(200, stats)

        return self._responder(404, {"error": "Ruta no encontrada"})

    def do_POST(self):
        ruta = urlparse(self.path).path

        if ruta == "/enlaces":
            body = self._leer_body()
            if body is None:
                return self._responder(400, {"error": "JSON inválido"})
            url_original = body.get("url")
            if not url_original:
                return self._responder(400, {"error": "Falta el campo 'url'"})

            codigo = almacen.guardar_enlace(url_original)
            return self._responder(201, {
                "codigo": codigo,
                "url_original": url_original,
                "url_corta": f"/r/{codigo}",
            })

        return self._responder(404, {"error": "Ruta no encontrada"})

    def log_message(self, format, *args):
        print(f"[acortador] {self.address_string()} - {format % args}")