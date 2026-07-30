import socket
import requests
import time


def run():

    print("\n========== DOMAIN ANALYZER ==========\n")

    domain = input("Introduce un dominio (ejemplo: google.com): ").strip()

    try:

        start = time.time()

        # Obtener IP del dominio
        ip = socket.gethostbyname(domain)

        # Conectar al sitio
        response = requests.get(
            f"https://{domain}",
            timeout=5
        )

        # Obtener información pública de la IP
        ip_info = requests.get(
            f"https://ipwho.is/{ip}",
            timeout=5
        ).json()

        end = time.time()

        print("\n========== RESULTADO ==========\n")

        print(f"[+] Dominio: {domain}")
        print(f"[+] Dirección IP: {ip}")
        print(f"[+] País: {ip_info.get('country', 'No disponible')}")
        print(f"[+] Ciudad: {ip_info.get('city', 'No disponible')}")
        print(f"[+] ISP: {ip_info.get('connection', {}).get('isp', 'No disponible')}")
        print(f"[+] Organización: {ip_info.get('connection', {}).get('org', 'No disponible')}")
        print(f"[+] Estado HTTP: {response.status_code}")
        print(f"[+] Servidor: {response.headers.get('Server', 'No identificado')}")
        print(f"[+] Tiempo de respuesta: {round((end-start)*1000, 2)} ms")

        print("\n===============================\n")

    except Exception as e:
        print(f"\n[!] Error: {e}")

    input("Presiona Enter para volver...")
