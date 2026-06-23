nivel_do_personagem = int(input("Digite o nível do personagem"))

if nivel_do_personagem >=20:
    print("Então, o seu personagem será um mago")
elif nivel_do_personagem >=11:
    print("Então, seu personagem será um arqueiro")
else:
    print("Então, seu personagem será um guerreiro")