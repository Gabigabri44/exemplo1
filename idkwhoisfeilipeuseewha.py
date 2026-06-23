estoque = [12, 0, 5, 0, 8]
for i in range(len(estoque)):
    if estoque[i] == 0:
        print(f"Atenção! Produto na posição {i} está esgotado! Repor agora!")