# Geração de Senhas Aleatórias
from random import random, choice
import string
from itertools import combinations_with_replacement
#  O módulo itertools fornece funções de alto desempenho e eficientes em memória para criar iteradores, facilitando operações como iterações, combinações e permutações.
#  A função combinations_with_replacement(iterable, r) gera todas as subsequências de comprimento r a partir do iterável de entrada, permitindo que elementos individuais sejam repetidos nas combinações.

print( "Tudo junto e misturado" )
print( "  string.ascii_letters   =", string.ascii_letters )
print( "  string.digits          =", string.digits )
print( "  string.punctuation     =", string.punctuation )
valores = string.ascii_letters + string.digits + string.punctuation
tam = 8
senha = ""

for i in range( tam ):
  senha += choice( valores )
print("  Senha aleatória de", tam, "dígitos:", senha)

def gerar_senhas(valores, tamanho):
  comb = list( combinations_with_replacement( valores, tamanho ) )
  print( comb )
  print("  Quantidade de combinações:", len( comb ) )

valores = 'abc'
print( "\nTodas as combinações de", valores, "com 3 caracteres" )
gerar_senhas( valores, 3)
# NÃO RETORNOU TODAS AS COMBINAÇÕES DE DETERMINADO TAMANHO
# Em vez de gerar todas as combinações possíveis [27], gera 10
# a-a-{abc} a-b-{abc} a-c-{abc}
# b-a-{abc} b-b-{abc} b-c-{abc}
# c-a-{abc} c-b-{abc} c-c-{abc}

Lista = []
for i in "abc":
  for j in "abc":
    for k in "abc":
      Lista.append( i+j+k )
print( "\nNo entanto, todas as combinações de", valores )
print( Lista )
print( "  Quantidade de combinações:", len(Lista) )
