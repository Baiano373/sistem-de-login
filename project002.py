import os
import json

arquivo = 'baiano.json'


def carregar_dados():
    if os.path.exists(arquivo):
        with open(arquivo, 'r') as f:
            return json.load(f)
    else:
        return []


def salvar_dados(lista):
    with open(arquivo, 'w') as f:
        json.dump(lista, f, indent=4)


usuarios = carregar_dados()


def cadastrar_usuario(lista):
    nome = input('nome completo: ')
    idade = int(input('idade: '))
    email = input('e-mail: ')

    novo_usuario = {
        'nome': nome,
        'idade': idade,
        'email': email
    }

    lista.append(novo_usuario)
    salvar_dados(lista)
    print('cadastro feito!')


def listar_usuario(lista):
    if len(lista) == 0:
        print('nenhum cadastro registrado ainda')
        return

    for u in lista:
        print(f"nome: {u['nome']}")
        print(f"idade: {u['idade']}")
        print(f"email: {u['email']}")
        print('==================')


def deletar_usuario(lista):
    emailalvo = input('qual email você deseja apagar: ')
    nova_lista = [u for u in lista if u['email'] != emailalvo]

    salvar_dados(nova_lista)
    print('usuario', emailalvo, 'removido com sucesso')

    return lista


while True:
    print('\n1. Cadastrar')
    print('2. Listar')
    print('3. Deletar Usuario')
    print('4. Sair/Fechar programa')

    opcao = int(input('Escolha uma opção: '))

    if opcao == 1:
        cadastrar_usuario(usuarios)

    elif opcao == 2:
        listar_usuario(usuarios)

    elif opcao == 3:
        usuarios = deletar_usuario(usuarios)

    elif opcao == 4:
        salvar_dados(usuarios)
        print('Dados salvos. Encerrando programa...')
        break

    else:
        print('Opção inválida!')
