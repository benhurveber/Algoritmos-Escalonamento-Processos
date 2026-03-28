from Processo import Processo
from random import randint

def criacao_automatica(lista_processos):
    for criacao in range(3):
        tempo_execucao = gerar_valores()
        tempo_chegada = gerar_valores()
        prioridade = gerar_valores()

        lista_processos.append(Processo(tempo_execucao, tempo_chegada, prioridade))
    
    print('\nProcessos criados com sucesso!')

def criacao_manual(lista_processos):
    print('\nA seguir iremos criar os processos de maneira manual.')
    for criacao in range(3):
        print(f'\nInsira as seguintes informações para o processo número {criacao + 1}')
        tempo_execucao = int(input('Tempo de execução do processo: '))
        tempo_chegada = int(input('Tempo de chegada do processo: '))
        prioridade = int(input('Prioridade do processo: '))

        lista_processos.append(Processo(tempo_execucao, tempo_chegada, prioridade))
    
    print('\nProcessos criados com sucesso!')

def gerar_valores():
    numero = randint(1, 15)
    return numero