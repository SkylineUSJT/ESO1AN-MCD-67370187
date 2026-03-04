Precos = {'lapis': 5.5, 'borracha': 7.0, 'caneta': 6.5}
print(Precos)
print("o preco da borracha eh:", Precos ['borracha'])
print(Precos.keys())
print(Precos.values())
print('caneta' in Precos)
print('caderno' in Precos)
del Precos['borracha']
print(Precos)
d = {'gato': 'cat', 'cachorro': 'dog'}
# Cria um novo dicionário com alguns dados
print(d['gato'])
# Identifica significado de uma entrada e mostra "cat"
print('gato' in d)
# Verifica se uma chave está e mostra "True"
print(d)
d['peixe'] = 'fish'
# Inclui um element em um dicionário
print(d['peixe'])
# Mostra "fish"
print(d['macaco'])
# KeyError: 'macaco' porque não é uma chave do dicionário d
print(d.get('macaco', 'N/A'))
# Busca um elemento com valor default para falha, mostra "N/A"
print(d.get('peixe', 'N/A'))
# Busca um elemento com valor default para falha, mostra "fish"
del d['peixe']
# Remove um element do dicionário
print(d.get('peixe', 'N/A'))
# Busca um elemento com valor default para falha, mostra "N/A"
