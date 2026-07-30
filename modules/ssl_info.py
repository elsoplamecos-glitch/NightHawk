import ssl
import socket


def run():

    print("\n========== SSL SCANNER ==========\n")

    domain = input("Dominio: ").strip()

    try:

        context = ssl.create_default_context()

        with socket.create_connection((domain, 443), timeout=5) as sock:

            with context.wrap_socket(sock, server_hostname=domain) as secure:

                cert = secure.getpeercert()

                print("\n========== RESULTADO ==========\n")

                print(f"[+] Dominio: {domain}")

                print(f"[+] TLS: {secure.version()}")

                print(f"[+] Expira: {cert['notAfter']}")

                subject = dict(x[0] for x in cert["subject"])

                issuer = dict(x[0] for x in cert["issuer"])

                print(f"[+] Emitido para: {subject.get('commonName')}")

                print(f"[+] Organización: {issuer.get('organizationName')}")

                print("\n===============================\n")

    except Exception as e:

        print(f"\n[!] Error: {e}")

    input("Presiona Enter para volver...")

