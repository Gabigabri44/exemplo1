vida_restante = int(input("Digite a quantidade de vida restante do seu personagem depois da batalha"))

if vida_restante >=70:
    print("Seu personagem teve uma vitória perfeita")
elif vida_restante >=30:
    print("Seu personagem teve uma simples vitória")
else:
    print("Seu personagem teve uma vitória por pouco")