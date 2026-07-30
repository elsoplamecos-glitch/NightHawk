import requests
from datetime import datetime
import os


def save_report(data):
    os.makedirs("reports", exist_ok=True)

    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"reports/ip_{data.get('ip')}_{date}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("""
🦅 NIGHTHAWK IP REPORT
======================

""")

        file.write(f"Fecha: {datetime.now()}\n\n")
        file.write(f"IP: {data.get('ip')}\n")
        file.write(f"País: {data.get('country')}\n")
        file.write(f"Ciudad: {data.get('city')}\n")
        file.write(f"Región: {data.get('region')}\n")
        file.write(f"ISP: {data.get('connection', {}).get('isp')}\n")
        file.write(f"Organización: {data.get('connection', {}).get('org')}\n")
        file.write(f"Latitud: {data.get('latitude')}\n")
        file.write(f"Longitud: {data.get('longitude')}\n")
        file.write(f"Zona horaria: {data.get('timezone', {}).get('id')}\n")

    return filename


def run():
    print("""
🦅 NIGHTHAWK - IP INFORMATION
""")

    ip = input("Introduce una IP: ")

    try:
        url = f"https://ipwho.is/{ip}"

        response = requests.get(url, timeout=10)
        data = response.json()

        if not data.get("success"):
            print("[!] No se pudo obtener información")
            return

        print("\n========== RESULTADO ==========")

        print(f"[+] IP: {data.get('ip')}")
        print(f"[+] País: {data.get('country')}")
        print(f"[+] Ciudad: {data.get('city')}")
        print(f"[+] Región: {data.get('region')}")
        print(f"[+] ISP: {data.get('connection', {}).get('isp')}")
        print(f"[+] Organización: {data.get('connection', {}).get('org')}")
        print(f"[+] Latitud: {data.get('latitude')}")
        print(f"[+] Longitud: {data.get('longitude')}")
        print(f"[+] Zona horaria: {data.get('timezone', {}).get('id')}")

        print("===============================")

        report = save_report(data)

        print(f"\n[+] Reporte guardado: {report}")

    except Exception as error:
        print(f"[!] Error: {error}")

    input("\nPresiona Enter para volver...")
