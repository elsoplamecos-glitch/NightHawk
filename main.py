from core.banner import show_banner
from modules import report_center
from modules import security_headers
from modules import dns_records
from modules import ssl_info
from modules import web_scan
from modules import domain_info
from modules import ip_info
from modules import dns_lookup
from modules import phone_info
from modules import social_check
import os


def banner():

    print("""
\033[96m
███╗   ██╗██╗ ██████╗ ██╗  ██╗████████╗
████╗  ██║██║██╔════╝ ██║  ██║╚══██╔══╝
██╔██╗ ██║██║██║  ███╗███████║   ██║
██║╚██╗██║██║██║   ██║██╔══██║   ██║
██║ ╚████║██║╚██████╔╝██║  ██║   ██║
╚═╝  ╚═══╝╚═╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝

        🦅 NightHawk OSINT Tool

              by NoXHawk
\033[0m
""")






def menu():

    while True:

        os.system("clear")

        banner()

        print("""
[1] Información de IP
[2] DNS Lookup
[3] Phone Information
[4] Username Search
[5] Domain Analyzer
[6] Website Scanner
[7] SSL Scanner
[8] DNS Records
[9] Security Headers
[10] Report Center
[0] Salir
""")


        option = input("NightHawk >> ")


        if option == "1":

            ip_info.run()


        elif option == "2":

            dns_lookup.run()


        elif option == "3":

            phone_info.run()


        elif option == "4":

            username = input("Introduce username: ")

            social_check.check_username(username)

        elif option == "5":

            domain_info.run()
        elif option == "6":

            web_scan.run()

        elif option == "7":

            ssl_info.run()

        elif option == "8":

            dns_records.run()

        elif option == "9":

            security_headers.run()

        elif option == "10":

            report_center.run()

        elif option == "0":

            print("Cerrando NightHawk...")
            break


        else:

            print("Opción inválida")
            input("Enter para continuar...")


if __name__ == "__main__":
    menu()
