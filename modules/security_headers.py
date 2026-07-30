import requests


def run():

    print("\n========== SECURITY HEADERS ==========\n")

    target = input("Introduce dominio o URL: ").strip()

    if not target.startswith("http://") and not target.startswith("https://"):
        target = "https://" + target

    try:

        response = requests.get(
            target,
            timeout=5
        )

        headers = response.headers

        security_headers = {
            "Strict-Transport-Security": "HSTS",
            "Content-Security-Policy": "CSP",
            "X-Frame-Options": "Clickjacking Protection",
            "X-Content-Type-Options": "MIME Protection",
            "Referrer-Policy": "Referrer Policy",
            "Permissions-Policy": "Permissions Policy"
        }

        score = 0

        print("\n========== RESULTADO ==========\n")

        print(f"[+] URL: {target}")
        print(f"[+] Estado HTTP: {response.status_code}\n")

        for header, name in security_headers.items():

            if header in headers:

                print(f"[+] {name}: ✔ Presente")
                score += 1

            else:

                print(f"[-] {name}: ✘ No encontrado")


        print("\n--------------------------------")

        print(f"Security Score: {score}/{len(security_headers)}")

        print("--------------------------------\n")


    except Exception as e:

        print(f"\n[!] Error: {e}")


    input("Presiona Enter para volver...")

