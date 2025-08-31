## Atividade-001 ##
  def cardapio():
    print("=== CARDÁPIO ===")
    menu = {
        1: ("misto", 15.00),
        2: ("carangueijo", 10.00),
        3: ("água", 6.00)
    }

    for codigo, (item, preco) in menu.items():
        print(f"{codigo} - {item} - R${preco:.2f}")

    try:
        escolha = int(input("Digite o código do item desejado: "))
        if escolha in menu:
            item, preco = menu[escolha]
            print(f"Você escolheu: {item} - R${preco:.2f}")
        else:
            print("Opção inválida.")
    except ValueError:
        print("Entrada inválida, digite apenas números.")

if __name__ == "__main__":
    cardapio()


## Atividade-002 ##


    def par_ou_impar():
    try:
        numero = int(input("Digite um número inteiro: "))
        if numero % 2 == 0:
            print(f"O número {numero} é PAR.")
        else:
            print(f"O número {numero} é ÍMPAR.")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")

if __name__ == "__main__":
    par_ou_impar()


## Atividade-003 ##


import random

def pedra_papel_tesoura():
    opcoes = ["pedra", "papel", "tesoura"]
    usuario = input("Escolha: pedra, papel ou tesoura: ").lower()

    if usuario not in opcoes:
        print("Opção inválida!")
        return

    computador = random.choice(opcoes)
    print(f"Você escolheu: {usuario}")
    print(f"O computador escolheu: {computador}")

    if usuario == computador:
        print("Empate!")
    elif (usuario == "pedra" and computador == "tesoura") or \
         (usuario == "tesoura" and computador == "papel") or \
         (usuario == "papel" and computador == "pedra"):
        print("Você venceu!")
    else:
        print("O computador venceu!")

if __name__ == "__main__":
    pedra_papel_tesoura()
