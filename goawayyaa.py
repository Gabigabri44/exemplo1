senha = "Python123"
numero_de_tentativas = 3

while numero_de_tentativas >=0:
    modo_desenvolvedor = str(input ("Você vai entrar no modo desenvolvedor/admin. Digite sua senha. (Você tem 3 tentativas.)"))

    if senha == modo_desenvolvedor:
        print("Login efetuado com sucesso!")
        break
    else:
        numero_de_tentativas = numero_de_tentativas - 1
        print("Senha inválida.")
        continue
print("Sistema bloqueado!")