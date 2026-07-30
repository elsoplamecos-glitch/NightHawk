import socket


def run():
    print("""
🦅 NIGHTHAWK - DNS LOOKUP
""")

    domain = input("Introduce un dominio: ")

    try:
        ip = socket.gethostbyname(domain)

        print("\n========== RESULTADO ==========")
        print(f"[+] Dominio: {domain}")
        print(f"[+] Dirección IP: {ip}")
        print("===============================")

    except Exception as error:
        print(f"[!] Error: {error}")

    input("\nPresiona Enter para volver...")
