quantidade_de_moedas = int(input("Digite a quantidade de moedas que você recebeu"))

if quantidade_de_moedas >=500:
    print("Você receberá recompensas de ouro")
elif quantidade_de_moedas >= 100:
    print("Você receberá recompensas de prata")
else:
    print("Você receberá recompensas de bronze")