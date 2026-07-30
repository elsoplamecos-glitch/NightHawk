import socket
import time
import requests


def run():

    print("\n========== WEBSITE SCANNER ==========\n")

    target = input("Introduce la URL o dominio: ").strip()

    if not target.startswith("http://") and not target.startswith("https://"):
        target = "https://" + target

    try:

        start = time.time()

        response = requests.get(
            target,
            timeout=5,
            allow_redirects=True
        )

        end = time.time()

        domain = target.replace("https://", "").replace("http://", "").split("/")[0]

        ip = socket.gethostbyname(domain)

        print("\n========== RESULTADO ==========\n")

        print(f"[+] URL: {target}")
        print(f"[+] Dirección IP: {ip}")
        print(f"[+] Estado HTTP: {response.status_code}")
        print(f"[+] HTTPS: {'Sí' if target.startswith('https://') else 'No'}")
        print(f"[+] Servidor: {response.headers.get('Server', 'No identificado')}")
        print(f"[+] Content-Type: {response.headers.get('Content-Type', 'No disponible')}")
        print(f"[+] Powered-By: {response.headers.get('X-Powered-By', 'No identificado')}")
        print(f"[+] Tiempo de respuesta: {round((end-start)*1000,2)} ms")

        print("\n========== HEADERS ==========\n")

        headers = [
            "Server",
            "Content-Type",
            "Content-Length",
            "Cache-Control",
            "Strict-Transport-Security",
            "Content-Security-Policy",
            "X-Frame-Options",
            "Referrer-Policy"
        ]

        for header in headers:

            print(f"{header}: {response.headers.get(header,'No disponible')}")

        print("\n===============================\n")

    except Exception as e:

        print(f"\n[!] Error: {e}")

    input("Presiona Enter para volver...")

