# Calculadora de Desconto Simples
nomeProduto = "Camiseta"
precoOriginal = 50.00
porcentagemDesconto = 20
valorDesconto = (porcentagemDesconto / 100) * precoOriginal
precoDescontado = precoOriginal - valorDesconto

# Exibindo os resultados
print("---DETALHES DA COMPRA ---")
print("Produto: {}".format(nomeProduto))
print("Preço Original: R$ {:.2f}".format(precoOriginal))
print("Desconto: {}%".format(porcentagemDesconto))  
print("Valor do Desconto: R$ {:.2f}".format(valorDesconto))
print("Preço com Desconto: R$ {:.2f}".format(precoDescontado))
print("-------------------------")