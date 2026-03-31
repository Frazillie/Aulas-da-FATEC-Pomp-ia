print("Escolha o que será calculado:")
print("1 - Volume da lata de oléo")
print("2 - Volume da caixa de papelão")

opção = int(input("Escolha uma opção"))
if opção == 1:
    print ("Calculando o volume da lata de óleo")
    raio = float(input("Digite o raio da lata de óleo: "))
    altura = float(input("Digite a altura da lata de óleo: "))
    volume = 3.14 * (raio ** 2) * altura
    print ( "O volume da lata de óleo é: {:.2f}")
elif opção == 2:
    print ("Calculando o volume da caixa de papelão")
    comprimento = float(input("Digite o comprimento da caixa de papelão: "))
    largura = float(input("Digite a largura da caixa de papelão: "))
    altura = float(input("Digite a altura da caixa de papelão: "))
    volume = comprimento * largura * altura
    print ( "O volume da caixa de papelão é: {:.2f}")
else:
    print ("Opção inválida")
