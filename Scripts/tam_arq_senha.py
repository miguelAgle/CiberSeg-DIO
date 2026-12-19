import string

# U = Universo: número de elementos armazenados em uma lista

def NumLinhas( comp_Menor, comp_Maior ):
    nL = 0
    for j in range( comp_Menor, comp_Maior+1 ):
        nL += (U ** j)
    return nL

def NumCar( comp_Menor, comp_Maior ):
    nC = 0
    for j in range( comp_Menor, comp_Maior+1 ):
        nC += (U ** j) * j
    return nC

def TamArquivo( comp_Menor, comp_Maior ):
    tA = ( NumLinhas( comp_Menor,comp_Maior ) + NumCar( comp_Menor,comp_Maior ) )
    cont = 0
    while ( tA > 1024 ):
        cont += 1
        tA /= 1024
    Unid = ["Bytes", "kiB", "MiB", "GiB", "TiB", "PiB", "EiB", "ZiB", "YiB"]
    # quilobyte  => quibibyte  kiB  2^10 B
    # megabyte   => mebibyte   MiB  2^20 B
    # gigabyte   => gibibyte   GiB  2^30 B
    # terabyte   => tebibyte   TiB  2^40 B
    # petabyte   => pebibyte   PiB  2^50 B
    # exabyte    => exbibyte   EiB  2^60 B
    # zettabyte  => zebibyte   ZiB  2^70 B
    # yottabyte  => yobibyte   YiB  2^80 B
    return tA, Unid[cont]

print( "string.ascii_lowercase =", len( string.ascii_lowercase ), "car.: " + string.ascii_lowercase )
print( "string.ascii_uppercase =", len( string.ascii_uppercase ), "car.: " + string.ascii_uppercase )
print( "string.ascii_letters   =", len( string.ascii_letters ), "car.: " + string.ascii_letters )
print( "string.digits          =", len( string.digits ), "car.: " + string.digits )
print( "string.punctuation     =", len( string.punctuation ), "caracteres: " + string.punctuation )

U = int(input( "\nTamanho do universo [ex.: 26]: " ) )
print( "Uma senha pode ter N a N+M caracteres" )
comp_Menor = int( input( "Menor senha [ex.: 5]: " ) )
comp_Maior = int( input( "Maior senha [ex.: 8]: " ) )

print( "\nTotal linhas/senhas do arquivo: ", NumLinhas( comp_Menor, comp_Maior ) )
print( "Total de caracteres do arquivo: ", NumCar( comp_Menor, comp_Maior ) )
print( "Tamanho do arquivo: ", TamArquivo( comp_Menor, comp_Maior ) )
