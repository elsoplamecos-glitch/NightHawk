import os


def save_phone_report(data):

    if not os.path.exists("reports"):
        os.makedirs("reports")


    clean_number = (
        data["numero"]
        .replace("+", "")
        .replace(" ", "")
        .replace("-", "")
    )


    filename = f"reports/phone_{clean_number}.txt"


    with open(filename, "w", encoding="utf-8") as file:

        file.write("""
========== NIGHTHAWK PHONE REPORT ==========

""")

        file.write(f"[+] Número: {data['numero']}\n")
        file.write(f"[+] Válido: {data['valido']}\n")
        file.write(f"[+] Región: {data['region']}\n")
        file.write(f"[+] Operador: {data['operador']}\n")
        file.write(f"[+] Tipo: {data['tipo']}\n")
        file.write(f"[+] Zona horaria: {data['zona']}\n")


        file.write("""
============================================
""")


    return filename

