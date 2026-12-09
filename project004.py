import json
import os

arquivo = indiano.json

def carregar_dados():
    if os.path.exists(arquivo):
        with open(arquivo, 'r') as f:
            return json.load(f)
    else:
        return []


def salvar_dados(lista):
    with open(arquivo, 'w') as f:
        json.dump(lista, f, indent=4)

def notas_alunos(lista):
    nome = str(input('Nome do aluno: '))
    nota1 = int(input('Passe a primeira nota do aluno: '))
    nota2 = int(input('Passe a segunda nota do aluno: '))
    nota3 = int(input('Passe a terceira nota do aluno: '))

    novo_aluno = {
        'nome': nome,
        'nota1': nota1,
        'nota2': nota2,
        'nota3': nota3

    }
    nota_bimestre = (nota1+nota2+nota3)/3
    lista.append(lista)
    salvar_dados(lista)
    carregar_dados(lista)


def listar_usuario(lista):
    if len(lista) == 0:
        print('nenhum cadastro registrado ainda')
        return

    for u in lista:
        print(f"nome: {u['nome']}")
        print(f"nota: {u['nota_bimestre']}")
while True:
    print('1. Dar nota')
    print('2. Ver a nota dos alunos')
    escolha = int(input('Escolha uma opção: '))

    if escolha == 1:
        notas_alunos(lista)

    elif escolha == 2:
        listar_usuarios(lista)

    else:
        print('Escolha inválida')