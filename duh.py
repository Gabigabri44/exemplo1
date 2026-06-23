portal = input("Escolha a cor do portal: Vermelho, azul, ou verde?")
match portal:
    case "Vermelho":
        print("Você entrou no Mundo de Fogo!")
    case "Azul":
        print("Você entrou no Reino das Águas!")
    case "Verde":
        print("Você entrou na Floresta Sombria!")
    case _:
        print("Portal Inválido! Você ficou preso no vazio!")