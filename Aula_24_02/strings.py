nome = 'Jose da Silva'
print(nome)
n = 'Joao'
sn = 'Souza'
nc = n + ' ' + sn
print(nc)
print(len(nome))
# Mostra o número de caracteres em "Jose da Silva", que é 14
print(nome.capitalize())
# Mostra "Jose da silva", com a primeira letra em maiúscula e as demais em minúsculas
print(nome.count('a'))
# Mostra o número de vezes que a letra 'a' aparece em "Jose da Silva", que é 3
print(nome.startswith('Jose'))
# Verifica se "Jose da Silva" começa com "Jose" e mostra "True"
print(nome.endswith('Silva'))
# Verifica se "Jose da Silva" termina com "Silva" e mostra "True"
print(nome.isalnum())
# Verifica se "Jose da Silva" é alfanumérico e mostra "False" (por causa do espaço) 
hello = 'hello'
# String literais se usa aspa simples
world = "world"
# ou aspas dupla indiferentemente
print(hello)
# Mostra "hello"
print(len(hello))
# Identifica o tamanho da String e mostra “5”
hw = hello + ' ' + world
# Operador “+” concatena Strings
print(hw)
# Mostra "hello world"
hw12 = '%s %s %d' % (hello, world, 12)
# formata como o printf da linguagem C
print(hw12)
# Mostra "hello world 12"
hw12 = '{} {} {}'.format(hello, world, 12)
print(hw12)
# Mostra "hello world 12"
s = "hello"
print(s.capitalize())
# Coloca em maiúsculo o 1a letra e mostra "Hello"
print(s.upper())
# Converte para maiúsculo tudo e mostra "HELLO"
print(s.rjust(7))
# Justifica à direita e mostra " hello"
print(s.center(7))
# Centraliza e mostra " hello "
print(s.replace('l', '(ell)'))
# troca todos ‘l’ por ‘ell’ e mostra "he(ell)(ell)o"
print(' world '.strip()) # Tira os espaços e mostra "world"