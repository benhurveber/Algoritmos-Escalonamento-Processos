from Processo import Processo
from random import randint

def criacao_automatica(lista_processos):
    quantidade_processos = int(input('\nQuantos processos deseja criar?\nEscolha: '))

    for criacao in range(quantidade_processos):
        tempo_execucao = gerar_valores()
        tempo_chegada = gerar_valores()
        prioridade = gerar_valores()

        lista_processos.append(Processo(tempo_execucao, tempo_chegada, prioridade))
    
    print('\nProcessos criados com sucesso!')

def criacao_manual(lista_processos):
    print('\nA seguir iremos criar os processos de maneira manual.\n')

    quantidade_processos = int(input('Quantos processos deseja criar?\nEscolha: '))

    for criacao in range(quantidade_processos):
        flag_verificacao = True

        print(f'\nInsira as seguintes informações para o processo número {criacao + 1}')

        while flag_verificacao:
            flag_verificacao = False

            try:
                tempo_execucao = int(input('Tempo de execução do processo: '))
                tempo_chegada = int(input('Tempo de chegada do processo: '))
                if tempo_chegada < 1:
                    raise ValueError
                prioridade = int(input('Prioridade do processo (quanto maior o inteiro, maior a prioridade): '))

            except ValueError:
                flag_verificacao = True
                print('\nO tempo de chegada deve ser superior a 0 (zero), uma vez que a contagem do tempo começa em 1 (um).\nTente novamente!\n')

        lista_processos.append(Processo(tempo_execucao, tempo_chegada, prioridade))
    
    print('\nProcessos criados com sucesso!')

def gerar_valores():
    numero = randint(1, 15)
    return numero
