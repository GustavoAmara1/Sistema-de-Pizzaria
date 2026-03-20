print('-' * 70)
print(' 🍕Bem vindos a Pizzaria Gustavo Amaral, a preferida dos campeões🍕') #menu das boas vindas
print('-' * 70)
print('-' * 27 + 'Cardapio' + '-' * 35)
print('---|' + '  TAMANHO  ' + '|  Pizza Salgada (PS)  ' + '|Pizza Doce(PD)  ' + '|---')
print('---|' + '     P     ' + '|      R$ 30.00        ' + '    R$ 34.00     ' + '|---')
print('---|' + '     M     ' + '|      R$ 45.00        ' + '    R$ 48.00     ' + '|---')
print('---|' + '     G     ' + '|      R$ 60.00        ' + '    R$ 66.00     ' + '|---')
print('-' * 70)

total = 0 #acumulador
while True: #laço do sabor
    sabor = input('Qual sabor você deseja ? (PD/PS)').upper()  # cliente vai dizer aqui o sabor que vai querer

    if sabor == 'PD':
        while True: #laço pro tamanho
            tamanho = input('qual tamanho você deseja ?').upper()  # aqui vai por o tamanho desejado
            if tamanho == 'G':
                valor = 66.00
                break
            elif tamanho == 'M':
                valor = 48.00
                break
            elif tamanho == 'P':
                valor = 34.00
                break
            else:
                print('Tamanho inválido!')  # else pra invalidar o tamanho caso o cliente por um valor inválido



    elif sabor == 'PS':
        while True:  #laço tamanho
            tamanho = input('Qual tamanho você deseja?: ').upper()
            if tamanho == 'G':
                valor = 60.00
                break
            elif tamanho == 'M':
                valor = 45.00
                break
            elif tamanho == 'P':
                valor = 30.00
                break
            else:
                print('Tamanho inválido!')


    else:
        print('sabor invalido!')
        continue

    print(f'Você pediu uma pizza {sabor} no tamanho {tamanho} - R$:{valor:.2f}')  # aqui vai ''listar'' o pedido e o valor do pedido
    total += valor
    adicionar = input('Deseja adicionar alguma coisa ? (S/N) ').upper()
    if adicionar == 'S':
       continue
    else:
        break #encerra o programa

print(f'\nTotal a pagar: R$ {total:.2f} ')
print('Obrigado pela preferência!!')  # aqui é o print da educação
