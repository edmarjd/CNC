# Some 0,1 dez mil vezes em Python (float64) e compare com 1000. Explique o resultado e proponha uma forma
# de calcular a soma sem erro acumulado

s = 0.0
t = 1000
for _ in range (10000) :
    int(s) += 0.1
if (s == t ) :
    print('os valores de s e t são iguais!')
else :
    print('Os valores de s e t são diferentes!')
    print('Deseja truncar o número e comparar?')
    op = int(input('1.SIM 2.NÃO '))
    if (op == 1) :
        s = int(s)
        print('Agora comparando:')
        print('O valor de s', s , 'é igual a t', t)
    
