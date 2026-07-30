import dns.resolver


def get_records(domain, record_type):

    try:
        answers = dns.resolver.resolve(domain, record_type)

        result = []

        for answer in answers:
            result.append(str(answer))

        return result

    except:
        return []


def run():

    print("\n========== DNS RECORDS ==========\n")

    domain = input("Dominio: ").strip()

    records = [
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT",
        "CNAME"
    ]

    print("\n========== RESULTADO ==========\n")
    print(f"[+] Dominio: {domain}\n")

    for record in records:

        print(f"--- {record} ---")

        data = get_records(domain, record)

        if data:

            for item in data:
                print(item)

        else:
            print("No encontrado")

        print()

    print("===============================\n")

    input("Presiona Enter para volver...")


