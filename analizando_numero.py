nu = int(input('Digite um número:'))
print('Analisando o número {}...'.format(nu))
u = nu // 1 % 10
d = nu // 10 % 10
c = nu // 100 % 10
mu = nu // 1000 % 10
md = nu // 10000 % 10
mc = nu // 100000 % 10
bu = nu // 1000000 % 10
bd = nu // 10000000 % 10
bc = nu // 100000000 % 10
t = nu // 1000000000 % 10
print('Analisando o número {}...'.format(nu))
print('Unidade: {}'.format(u))
print('Dezena: {}'.format(d))
print('Centena: {}'.format(c))
print('unidade de Milhar: {}'.format(mu))
print('dezena de Milhar: {}'.format(md))
print('centena de Milhar: {}'.format(mc))
print('unidade de bilhões: {}'.format(bu))
print('dezenas de bilhões: {}'.format(bd))
print('centena de bilhões: {}'.format(bc))
print('trilhão: {}'.format(t))