import math
#entradas
assinantes = int(input('Assisantes atuaios: '))
mensalidade = float(input('valor da mensalidade: '))
taxa = float(input('taxa de crecimento mensal (%): '))/100
meses = int(input('meses de projeção: '))

#processamento
assinantes_finais = assinantes * math.pow((1+taxa), meses)
receita_final = assinantes_finais * mensalidade

#saida
print(f'Assisnantes estimados: {assinantes_finais:.0f}')
print (f'Receita mensal estima R$: {receita_final:.2f}')