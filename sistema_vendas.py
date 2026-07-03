
estoque_produtos = {
1 : {"nome":"Shi-tzu", "preço": 400.00, "quantidade": 2 },
2 : {"nome":"Pastor-Alemão", "preço": 800.00, "quantidade": 7 },
3 : {"nome":"Pintcher", "preço": 500.00, "quantidade": 15 },
4 : {"nome":"Corgi", "preço": 800.00, "quantidade": 8 },
5 : {"nome":"Husky-Siberiano", "preço": 1000.00, "quantidade": 18 },
6 : {"nome":"Poodle", "preço": 900.00, "quantidade": 2 },
7 : {"nome":"Dálmata", "preço": 200.00, "quantidade": 8 },
8 : {"nome":"Chiuaua", "preço": 600.00, "quantidade": 7 },
9 : {"nome":"Golden", "preço": 1200.00, "quantidade": 7 },
10 : {"nome":"Spitz-Alemão", "preço": 850.00, "quantidade": 7 },


}

carrinho = []
subtotal = 0

while True:

    print(".-.-" *8)
    print ("Seja Bem-Vindo !")
    print (".-.-"*8)
    print ("[1] Visualizar Estoque")
    print ("[2] Adicionar Item ao Carrinho")
    print ("[3] Visualizar Carrinho")
    print ("[4] Finalizar Compra")
    print ("[0] Sair do Sistema")
    print (".-.-"*5)

    opcao = int(input( "Escolha uma opção: "))

    if opcao == 1:
        print ("Visualizando Estoque...")
        print("ID   - NOME          -   VALOR     - QUANTIDADE")
        for chave, valor in estoque_produtos.items():
            print(f"{chave}:{valor}")

    elif opcao == 2:
        print("Adicionando itens ao carrinho...")
        id_produto = int(input("Qual ID do produto voce deseja comprar ?"))
        if id_produto in estoque_produtos:
            qtd_produto = int(input("Quantas Unidades voce deseja ?"))
            if qtd_produto <= 0:
                print ("Quantidade Inválida!")
            elif qtd_produto <= estoque_produtos[id_produto]["quantidade"]:
                item = {   "qtd" : qtd_produto,
                           "nome" : estoque_produtos[id_produto]["nome"],
                           "preco" : estoque_produtos[id_produto]["preco"],
                           "preco_total": qtd_produto * estoque_produtos[id_produto]["preco"]

                }
                carrinho.append(item)
                estoque_produtos[id_produto]["quantidade"] -= qtd_produto
                print(item)

            else:
                print(f"Quantidade indisponivel, temos apenas {estoque_produtos[id_produto]["quantidade"]} no estoque.")
        else:
            print ("ID informado não existe no estoque!")

    elif opcao == 3:
        if carrinho:
            print("Visualizando Carrinho")
            for i in carrinho:
                print (f"{i["qtd"]}x {i["nome"]} no valor de R${i["preco"]}(cada)\nTotal R${i["preco_total"]}")
                if subtotal != i["preco_total"]:
                     subtotal += i("preco-total")
            print (f"Subtotal da Compra R${subtotal}")
        else:
            print(carrinho if carrinho else "Carrinho Vazio")

    elif opcao == 4:
        print("Finalizando a Compra.")
        if not carrinho:
            print ("O seu carrinho, esta vazio, nao e possivel finaliozar a compra ")
        else:
         desconto = 0
        cupom = input (" Digite um cupom de desconto ou caso não tenha um, pressione ENTER: ")

        if cupom == "DEV10":
            desconto = subtotal * 0.1
            print ("Cupom válido: Voce obteve 10% de desconto")
        elif cupom == "DEV20" and subtotal > 500:
            desconto = subtotal * 0.2
            print("Cupom válido: Voce obteve 20% de desconto")

        elif len(cupom) == 0:
            print ("Nenhum cuopom foi adicionado")
        else:
            print ("Cupom inválido. Nenhum desconto adicionado")

        print ("----------- RESUMO DO PEDIDO ----------")
        print (f"Subtotal da compra: R${subtotal:.2f}")
        print(f"Desconto: R${desconto:.2f}")
        print(f"Valor final: R${subtotal - desconto :.2f}")
        print  ("-" * 30)





    elif opcao == 0:
        print ("Sistema encerrado.")
        break
    else:
        print ("Opcao invalida, tente novamente")





