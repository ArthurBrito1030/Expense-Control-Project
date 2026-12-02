import json

ARQUIVO = "despesas.json"


def carregar_despesas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Aviso: o arquivo de despesas está corrompido. Começando vazio.")
        return []
    return converter_formato(despesas)
    

def salvar_despesas(despesas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(despesas, arquivo, ensure_ascii=False, indent=4)


def registrar_despesa(despesas):
    while True:
        descricao = input("Digite a descrição da despesa: ").strip()
        if descricao == "":
            print("A descrição não pode ser vazia.")
            continue
        break

    while True:
        try:
            valor = float(input("Digite o valor da despesa: "))
        except ValueError:
            print("Valor inválido. Por favor, digite um número.")
            continue
        if valor <= 0:
            print("O valor deve ser maior que zero.")
            continue
        break
    despesas.append({"descricao": descricao, "valor": valor})
    print("Despesa registrada com sucesso!")
        

def listar_despesas(despesas):
    if not despesas:
        print("Nenhuma despesa registrada.")
    else:
        print("Despesas registradas:")
        for despesa in despesas:
            print(f'{despesa["descricao"]}: R${despesa["valor"]:.2f}')


def consultar_total_gasto(despesas):
    total = sum(despesa["valor"] for despesa in despesas)
    return total

def converter_formato(despesas):
    if despesas and isinstance(despesas[0], list):
        return [{"descricao": d[0], "valor": d[1]} for d in despesas]
    return despesas

print("CONTROLE DE DESPESAS")

despesas = carregar_despesas()

opcao = ""

while opcao != "4":
    print("1 - Registrar despesa")
    print("2 - Listar despesas")
    print("3 - Consultar total gasto")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        registrar_despesa(despesas)
        salvar_despesas(despesas)

    elif opcao == "2":
        listar_despesas(despesas)

    elif opcao == "3":
        total_gasto = consultar_total_gasto(despesas)
        print(f"Total gasto: R${total_gasto:.2f}")

    elif opcao == "4":
        print("Saindo do programa...")

    else:
        print("Opção inválida")



