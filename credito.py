
def taxa_por_score(score):

    if score < 0 or score > 1000:
        print("Score inválido! Informe um valor entre 0 e 1000.")
        return None

    elif score >= 750:
        return 4

    elif score >= 500:
        return 3

    elif score >= 250:
        return 2

    else:
        return 1


def calcular_parcela(valor, taxa, meses):

    return (valor * taxa) / (1 - ((1 + taxa) ** -meses))


def aprovar(parcela, renda):

    if parcela > (renda * 0.30):
        print("O valor da parcela ultrapassa 30% da renda.")
        print("Crédito não aprovado.")
        return False

    else:
        print("Parabéns! Seu crédito foi aprovado.")
        return True


def main():

    try:
        score = int(input("Digite seu score: "))
        taxa = taxa_por_score(score)

        if taxa is None:
            return

        valor = float(input("Digite o valor financiado: R$ "))

        if valor <= 0:
            print("O valor financiado deve ser maior que zero.")
            return

        meses = int(input("Digite a quantidade de meses: "))

        if meses <= 0:
            print("O prazo deve ser maior que zero.")
            return

        taxa_decimal = taxa / 100

        parcela = calcular_parcela(valor, taxa_decimal, meses)

        print(f"\nTaxa de juros: {taxa}% ao mês")
        print(f"Valor financiado: R$ {valor:.2f}")
        print(f"Quantidade de parcelas: {meses}")
        print(f"Valor da parcela: R$ {parcela:.2f}")
        print(f"Valor total: R$ {parcela*meses:.2f}")

        renda = float(input("Digite sua renda mensal: R$ "))

        if renda <= 0:
            print("A renda deve ser maior que zero.")
            return

        aprovar(parcela, renda)

    except ValueError:
        print("Entrada inválida! Digite apenas valores numéricos.")


if __name__ == "__main__":
    main()
