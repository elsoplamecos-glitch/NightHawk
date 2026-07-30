import requests


def check_username(username):

    sites = {
        "GitHub": f"https://github.com/{username}",
        "Reddit": f"https://www.reddit.com/user/{username}",
        "GitLab": f"https://gitlab.com/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "Instagram": f"https://www.instagram.com/{username}/",
    }


    print("""
========== SOCIAL CHECK ==========
""")


    headers = {
        "User-Agent": "NightHawk OSINT Tool"
    }


    found = []


    for name, url in sites.items():

        try:

            response = requests.get(
                url,
                headers=headers,
                timeout=5
            )


            if response.status_code == 200:

                print(f"""
[+] {name}: Encontrado ✅
    🔗 {url}
""")

                found.append(
                    f"{name}: {url}"
                )


            else:

                print(f"[+] {name}: No encontrado")


        except:

            print(f"[+] {name}: Error")


    print("""
==================================
""")


    if found:

        with open(
            f"reports/social_{username}.txt",
            "w"
        ) as file:

            file.write(
                "NightHawk Social Report\n\n"
            )

            for item in found:

                file.write(
                    item + "\n"
                )


        print(
            f"[+] Reporte guardado: reports/social_{username}.txt"
        )


    input("\nPresiona Enter para volver...")
