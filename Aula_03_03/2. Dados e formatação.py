def leitura():
    nome = input("Digite seu nome: ")
    sobrenome = input("Digite seu sobrenome: ")
    nomecompleto = nome +" "+sobrenome
    print("Seu nome completo é:",nomecompleto)
leitura()

#Exemplo com tipo de dados int (inteiro):
def potencia(a,b):
    c = a**b
    return c
x = int(input("Digite um valor: "))
y = int(input("Digite o valor de potêcia: "))
print(potencia(x,y))

def soma(a,b):
    c = a + b
    return c
x = float(input("Digite um valor: "))
y = float(input("Digite um valor: "))
print(soma(x,y))

'''
a) format para String: “:[preencher][alinhar][largura].[precisão]”.format(<string>)
Onde:
[preencher]: Qualquer caractere.
[alinhar]: “<” para alinhar à esquerda, “>” à direita e “^” ao centro.
[largura]: Largura mínima do campo.
[precisão] Largura máxima do campo.
Veja um exemplo:
'''
s = "Teste String"
# alinha ao lado direito com 20 espaços em branco
print("{0:>20}".format(s))
# alinha a direita com 20 símbolos #
print("{0:#>20}".format(s))
# alinha ao centro com 10 “ “ a esquerda e 10 “ “ a direita
print("{0:^20}".format(s))
# Imprime só as primeiras cincos letras
print("{0:.5}".format(s))

print("{0:4}".format(-123))
# aparece '-123'
print("{0:4}".format(123))
# aparece ' 123'
print("{0:4.2f}".format(33.3287))
# aparece '33.33'
print("{0:+4.2f}".format(33.3287))
# aparece '+33.33'
print("{0:+4.2e}".format(33.3287))
# aparece '+3.33e+01'
print("{0:b}".format(123))
# aparece '1111011'



