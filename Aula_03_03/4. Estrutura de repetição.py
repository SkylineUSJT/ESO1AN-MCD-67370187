#4.1 laço while
senha = "54321"
leitura = " "
while (leitura != senha):
    leitura = input("Digite sua senha: ")
    if leitura == senha: print("Acesso Liberado")
    else: print("Senha incorreta, Tente Novamente")

# Exemplo: Encontrar a soma de 5 valores. 
contador = 0
somador = 0
while contador < 5:
    contador = contador + 1
    valor = float(input("Digite o "+ str(contador) +"º valor: "))
    somador = somador + valor
print("Somna = ",somador)

#4.2 Laço For
'''Sintaxe:
for <variável> in range (<início>, <limite>, <passo>):
 <instruções>
ou
for <variável> in <lista>:
 <instruções>  
'''
# a) Encontrar a soma S = 1+4+7+10+13+16+19
s = 0
for x in range (1,20,3):
    s = s+x
print(f"Soma = {s}")

# b) As notas de um aluno estão armazenadas em uma lista. Calcular a média dessas notas

lista_notas = [3.4,6.6,8,9,10,9.5,8.8,4.3]
soma = 0
for nota in lista_notas:
    soma = soma + nota
média = soma/len(lista_notas)
print(f"Média = {média:.4f}")

def CalcMedia(lista):
    soma = 0
    for nota in lista:
        soma = soma + nota
        return soma/len(lista)

lista_notas = [3.4,6.6,8,9,10,9.5,8.8,4.3]
media = CalcMedia(lista_notas)
print(f"Média = {média:.4f}")

def categoria(idade):
 if idade < 3:
    ctg = 'Bebê'
 elif idade < 10:
    ctg = 'Infantil'
 elif idade < 14:
    ctg = 'Junior'
 elif idade < 18:
    ctg = 'Adolescente'
 elif idade < 30:
    ctg = 'Jovem'
 else:
    ctg = 'Adulto'
 return ctg

idd = int(input("Digite sua idade:"))
print("Sua categoria é:", categoria(idd))

def MaiorValor(lista):
    if len(lista) > 0:
      maior = lista[0]
    else:
      maior = 0
    for valor in lista:
      if valor > maior:
         maior = valor
    return valor

ListaNotas= [3.4,6.6,8,9,10,9.5,8.8,4.3]
resultado = MaiorValor(ListaNotas)
print(resultado)

''' Para ler uma lista basta usar a instrução “for” com o “range”. Veja esta função “Leitura” que
recebe uma lista e inclui uma determinada quantidade de valores inteiros na lista:'''

def leitura(lista,qtd):
   for i in range(1, 1+qtd):
      lista.append(int(input("Digite o valor do elemento ")))

lista_notas = []
leitura(lista_notas,5)
print(lista_notas)

'''Agora veremos um exemplo de uso de funções com dicionários. Neste exemplos criamos uma
agenda simples com nomes e telefones:
'''

def cria():
   d = {}
   return d

def inclui(d):
   nome = input("Digite um nome a incluir: ")
   if nome in d:
      print("Nome já existe, Não pode ser incluído")
   else:
      fone = input("Digite um fone: ")
      d[nome] = fone

def consulta(d):
   nome = input("Digite o nome a consultar: ")
   print("Telefone:", d.get(nome, "Não Disponível"))

def altera(d):
   nome = input("Digite o nome do fone e alterar: ")
   print("Telefone Atual:", d.get(nome, "Não Disponível"))
   if nome in d:
      fone = input("Digite o nome fone: ")
      d[nome] = fone
      print("Telefone Alterado!!")
   else:
      print("Telefone Não pode ser alterado!")

def exclui(d):
   nome = input("Digite o nome a excluir: ")
   if nome in d:
      del d[nome]
      print("Nome e fone excluídos")
   else:
      print("Nome inexistente!")

def mostra(d):
   print("Agenda:")
   for nome in d.keys():
      print(nome,d[nome])

# Uma possível alternativa para o programa principal é a apresentação de um menu de opções:    

agenda = cria()
opc = 10
while opc != 10:
   opc = int(input("Digite 0.Sair,1.Inc,2.Con,3.Alt,4.Exc,5.Most:"))
   if opc == 1:
        inclui(agenda)
   elif opc == 2:
        consulta(agenda)
   elif opc == 3:
        altera(agenda)
   elif opc == 4:
        exclui(agenda)
   elif opc == 5:
        mostra(agenda)
   elif opc == 0:
        print("Bye!")
   else:
        print("Opção inválida!")
 