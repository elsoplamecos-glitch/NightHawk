import os
from datetime import datetime


def save_report(module, target, content):

    folder = "reports"

    if not os.path.exists(folder):
        os.makedirs(folder)

    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"{folder}/{module}_{target}_{date}.txt"

    with open(filename, "w", encoding="utf-8") as file:

        file.write("""
=====================================
        NightHawk OSINT Report
=====================================

""")

        file.write(f"Module: {module}\n")
        file.write(f"Target: {target}\n")
        file.write(f"Date: {date}\n")

        file.write("\n=====================================\n\n")

        file.write(content)

        file.write("\n\n=====================================\n")


    return filename
