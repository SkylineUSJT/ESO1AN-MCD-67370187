nota = float(input("Digite sua nota na disciplina:"))
if nota < 6.0:
     print('Reprovado!')

nota = float(input("Digite sua nota na disciplina:"))
if nota >= 6.0:
    print('Aprovado!')
else:
    print('Reprovado!')

idade = int(input("Digite sua idade:"))
if idade < 3:
    print('Bebê')
elif idade < 10:
    print('Infantil')
elif idade < 14:
    print('Junior')
elif idade < 18:
    print('Adolescente')
elif idade < 30:
    print('Jovem')
else:
    print('Adulto')

