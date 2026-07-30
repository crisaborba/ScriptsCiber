import socket

# ------ Buscando o input dos dados para pesquisar ------
endereço = input("Digite o endereço que deseja escanear: ")
porta = [80,443,22,21,8080,8443,53,3306,5432,25]
tempo = int(input("Digite o tempo de espera para a conexão (em segundos): "))
print(f"Escaneando o endereço {endereço} nas portas: {porta}, voltando somente as que estiverem abertas em {tempo} segundos")

# ------ Escaneando as portas ------
for port in porta:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(tempo)
    code = client.connect_ex((endereço, port))

# ------ Verificando se a porta está aberta ------
    if code == 0:
        print(f"A porta {port} está aberta.")