import dns.resolver

alvo = input("Digite o endereço que você quer escanear: ")

resolver = dns.resolver.Resolver()
arquivo = open("wordlistdns.txt", "r")
subdominios = arquivo.read().splitlines()

for subdominio in subdominios:

    try:
        sub_alvo = f"{subdominio}.{alvo}"
        result = resolver.resolve(sub_alvo, "A")
        for ipval in result:
            print(sub_alvo, "-->", ipval.to_text())
    except dns.resolver.NXDOMAIN:
        pass