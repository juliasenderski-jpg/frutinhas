frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

# 1
print(frutas[0]) # primeiro elemento
print(frutas[len(frutas)-1]) # último sem índice negativo

print(frutas[0])
print(frutas[-1]) # usando índice negativo

# 2
frutas.append('morango')
frutas.insert(2, 'kiwi')

# 3
frutas.remove('banana')

print(frutas)

# 4
for numero in numeros:
    if numero > 15:
        print(numero)

# 5
print(sorted(numeros)) # crescente
print(sorted(numeros, reverse=True)) # decrescente
Exercício 2 — Fatiamento (Slicing) de Listas
Python
letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

# 1
print(letras[:4])

# 2
print(letras[2:7])

# 3
print(letras[-3:])

# 4
print(letras[::-1])

# 5
print(letras[::2])
Exercício 3 — List Comprehension
Python
# Exemplo de list comprehension:
# quadrados = [x**2 for x in range(10)]

palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21))

# 1
quadrados = [x**2 for x in range(1, 11)]
print(quadrados)

# 2
pares = [x for x in numeros if x % 2 == 0]
print(pares)

# 3
tamanhos = [len(palavra) for palavra in palavras]
print(tamanhos)

# 4
maiusculas = [palavra.upper() for palavra in palavras if len(palavra) > 5]
print(maiusculas)

# 5
tuplas = [(x, x**2) for x in range(1, 6)]
print(tuplas)
Exercício 4 — Funções Úteis de Listas
Python
notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

# 1
media = sum(notas) / len(notas)
print(f"Média: {media:.2f}")

# 2
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))

acima_media = 0

for nota in notas:
    if nota > media:
        acima_media += 1

print("Alunos acima da média:", acima_media)

# 3
print("Ana aparece:", nomes.count('Ana'), "vezes")

# 4
print("Índice de Bruno:", nomes.index('Bruno'))

# 5
sem_repeticao = []

for nome in nomes:
    if nome not in sem_repeticao:
        sem_repeticao.append(nome)

print(sem_repeticao)
Exercício 5 — Listas Aninhadas (Matrizes)
Python
# Tabela de notas: cada sublista = [nome, nota1, nota2, nota3]

turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5],
]

# 1
maiores_medias = []

for aluno in turma:
    nome = aluno[0]
    media = sum(aluno[1:]) / 3

    print(nome, "-", f"Média: {media:.2f}")

    maiores_medias.append([nome, media])

# 2
melhor_aluno = max(maiores_medias, key=lambda x: x[1])

print("Maior média:", melhor_aluno[0])

# 3
aprovados = []
reprovados = []

for aluno in turma:
    media = sum(aluno[1:]) / 3

    if media >= 6.0:
        aprovados.append(aluno[0])
    else:
        reprovados.append(aluno[0])

print("Aprovados:", aprovados)
print("Reprovados:", reprovados)

# 4
soma_medias = 0

for aluno in turma:
    soma_medias += sum(aluno[1:]) / 3

media_geral = soma_medias / len(turma)

print(f"Média geral: {media_geral:.2f}")

# 5
turma.append(['Felipe', 8.0, 7.5, 8.5])

ranking = sorted(
    turma,
    key=lambda aluno: sum(aluno[1:]) / 3,
    reverse=True
)

print("\nRanking da turma:")

for aluno in ranking:
    media = sum(aluno[1:]) / 3
    print(aluno[0], "-", f"Média: {media:.2f}")
