from datetime import datetime

# Programa que calcula quantos dias a pessoa está viva

data_nascimento = input("Digite sua data de nascimento (formato DD/MM/AAAA): ")
dia, mes, ano = map(int, data_nascimento.split('/'))
nascimento = datetime(ano, mes, dia)
hoje = datetime.now()

dias_vivo = (hoje - nascimento).days

print(f"Você está vivo há {dias_vivo} dias! 🗓️")
