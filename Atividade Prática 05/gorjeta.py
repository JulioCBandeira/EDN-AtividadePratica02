# Função para calcular a gorjeta

def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    gorjeta = valor_conta * (porcentagem_gorjeta / 100)
    return gorjeta

# Exemplo de uso
valor = float(input("Digite o valor total da conta: R$ "))
porcentagem = float(input("Digite a porcentagem de gorjeta desejada: "))

resultado = calcular_gorjeta(valor, porcentagem)
print(f"Valor da gorjeta: R$ {resultado:.2f}")
