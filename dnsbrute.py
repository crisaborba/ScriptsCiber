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
        continue
    except dns.resolver.NoAnswer:
        continue
    except dns.resolver.Timeout:
        print(f"Timeout ao tentar resolver {sub_alvo}")
        continue
    except dns.exception.DNSException as e:
        print(f"Erro ao tentar resolver {sub_alvo}: {e}")
        continue