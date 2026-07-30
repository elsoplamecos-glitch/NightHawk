import os


def run():

    print("\n========== REPORT CENTER ==========\n")

    folder = "reports"

    if not os.path.exists(folder):

        print("[!] No existe la carpeta reports")
        input("Presiona Enter para volver...")
        return


    files = os.listdir(folder)

    if not files:

        print("[!] No hay reportes todavía")
        input("Presiona Enter para volver...")
        return


    for index, file in enumerate(files, start=1):

        print(f"[{index}] {file}")


    print("\n[0] Volver\n")


    option = input("Selecciona un reporte: ")


    if option == "0":
        return


    try:

        selected = files[int(option)-1]

        path = os.path.join(folder, selected)


        print("\n========== CONTENIDO ==========\n")

        with open(path, "r", encoding="utf-8") as report:

            print(report.read())


        print("\n===============================\n")


    except:

        print("[!] Opción inválida")


    input("Presiona Enter para volver...")
