import random
import string

# Gerador de senhas seguras
tamanho = int(input("Digite o tamanho da senha desejada: "))

# Letras, números e símbolos
caracteres = string.ascii_letters + string.digits + string.punctuation

# Gera a senha aleatória
senha = ''.join(random.choice(caracteres) for _ in range(tamanho))

print(f"Sua senha segura é: {senha}")
