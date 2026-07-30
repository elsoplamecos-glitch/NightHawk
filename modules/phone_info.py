import phonenumbers

from modules.report import save_phone_report
from phonenumbers import geocoder
from phonenumbers import carrier
from phonenumbers import timezone
from phonenumbers import PhoneNumberType


def run():

    print("""
🦅 NIGHTHAWK - PHONE INFORMATION
""")

    number = input("Introduce un número con código país (+52, +1, etc): ")

    try:

        phone = phonenumbers.parse(number)

        valid = phonenumbers.is_valid_number(phone)

        region = geocoder.description_for_number(
            phone,
            "es"
        )

        if not region:
            region = "No disponible"


        operator = carrier.name_for_number(
            phone,
            "es"
        )

        if not operator:
            operator = "No identificado"


        zones = timezone.time_zones_for_number(phone)

        if zones:
            zones = ", ".join(zones)
        else:
            zones = "No disponible"


        phone_type = phonenumbers.number_type(phone)

        if phone_type == PhoneNumberType.MOBILE:
            phone_type = "Móvil"

        elif phone_type == PhoneNumberType.FIXED_LINE:
            phone_type = "Línea fija"

        elif phone_type == PhoneNumberType.FIXED_LINE_OR_MOBILE:
            phone_type = "No determinado"

        else:
            phone_type = "Desconocido"



        print("""
========== RESULTADO ==========
""")

        print(f"[+] Número: {number}")
        print(f"[+] Válido: {'Sí' if valid else 'No'}")
        print(f"[+] Región: {region}")
        print(f"[+] Operador: {operator}")
        print(f"[+] Tipo: {phone_type}")
        print(f"[+] Zona horaria: {zones}")
        data = {
            "numero": number,
            "valido": "Sí" if valid else "No",
            "region": region,
            "operador": operator,
            "tipo": phone_type,
            "zona": zones
        }


        report = save_phone_report(data)

        print(f"\n[+] Reporte guardado: {report}")

        print("""
===============================
""")


    except Exception as error:

        print(f"[!] Error: {error}")


    input("Presiona Enter para volver...")
