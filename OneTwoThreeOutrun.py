loja = input("O que você deseja comprar?")
quantidade_de_ouro_do_jogador =150
match loja:
    case "Espada":
        if quantidade_de_ouro_do_jogador >=100:
            print("Aqui está sua espada!")
        else:
            print("Você não tem moedas suficientes para comprar essa espada!")
    case "Escudo":
        if quantidade_de_ouro_do_jogador >=50:
            print("Aqui está seu escudo!")
        else:
            print("Você não tem moedas suficientes para comprar esse escudo!")