resposta = 'S'
while resposta != 'N' :
    valor = float(input('Informe o valor:'))

    if valor > 1000:
        desconto = valor * 0.1
        valor-= desconto
        print(f'O valor à pagar é : {valor}')
    resposta = input('Quer continuar [S/N]?').upper()

print('Programa encerrado')
