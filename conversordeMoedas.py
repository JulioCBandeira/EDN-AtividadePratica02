valorReais = 100.00
taxaDolar = 5.20
taxaEuro = 6.15
conversaoDolar = valorReais / taxaDolar
conversaoEuro = valorReais / taxaEuro

print("R$ {:.2f} equivalem a US$ {:.2f}".format(valorReais, conversaoDolar))
print("R$ {:.2f} equivalem a € {:.2f}".format(valorReais, conversaoEuro))