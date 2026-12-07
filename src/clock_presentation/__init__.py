"""Petit serveur web qui affiche le chrono de la présentation."""

import argparse
import socket
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

STATIC_DIR = Path(__file__).parent / "static"


def _lan_ip() -> str | None:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
    except OSError:
        return None


class _QuietServer(ThreadingHTTPServer):
    """Ignore les connexions coupées par le navigateur (fréquent sur téléphone)."""

    def handle_error(self, request, client_address):
        if isinstance(sys.exc_info()[1], (ConnectionResetError, BrokenPipeError)):
            return
        super().handle_error(request, client_address)


def main() -> None:
    parser = argparse.ArgumentParser(description="Chrono de présentation")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--host", default="0.0.0.0", help="0.0.0.0 = accessible depuis le téléphone (même Wi-Fi)")
    args = parser.parse_args()

    handler = partial(SimpleHTTPRequestHandler, directory=str(STATIC_DIR))
    server = _QuietServer((args.host, args.port), handler)

    print(f"Chrono lancé : http://localhost:{args.port}", flush=True)
    ip = _lan_ip()
    if args.host == "0.0.0.0" and ip:
        print(f"Depuis le téléphone (même Wi-Fi) : http://{ip}:{args.port}", flush=True)
    print("Ctrl+C pour arrêter.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt.", flush=True)
    finally:
        server.server_close()
