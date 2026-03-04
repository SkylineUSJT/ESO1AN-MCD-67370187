xs = [3, 1, 2, 'texto']
# Cria a lista
print(xs, xs[2])
# Mostra "[3, 1, 2] 2"
print(xs[-1])
# Indices negativos contam a partir do fim da lista e mostra "2"
xs[2] = 'texto'
# Listas podem ter elementos de tipos diferentes
print(xs)
# Mostra "[3, 1, 'texto']"
xs.append('outro')
# Coloca um novo elemento no fim da lista
print(xs)
# Mostra "[3, 1, 'texto', 'outro']"
x = xs.pop()
# Remove e retorna o ultimo elemento da lista
print(x, xs)
# Mostra "bar [3, 1, 'texto']"
animais = ['gato', 'cachorro', 'macaco']
# A seguir um Loop com a lista animais
for animal in animais:
 print(animal)
# O recurso de Loop (repetição) acima conheceremos na próxima aula
l1 = list(range(5))
print(l1)
l2 = list(range(3,8))
print(l2)
l3 = list(range(2,11,3))
print(l3)
l4 = l1 + l2
print(l4)
l5 = l3 * 4
print(l5)
l6 = [9 , 'texto' , 5.7 , [16, 11 , 18] , "Python" , [7 , 8]]
print(l6)
l7 = l6[1:4]
print(l7)
l8 = l6[2:]
print(l8)
l9 = l6[:4]
print(l9)
