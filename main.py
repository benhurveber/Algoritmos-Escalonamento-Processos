from Escalonamento_Processos import Escalonamento_Processos
import funcoes

lista_processos = []
flag_principal = True

while flag_principal:
    lista_processos.clear()

    criacao_processos = int(input('Deseja criar os processos de maneira automática ou manual?\n[1] Automática\n[2] Manual\nEscolha: '))
    if criacao_processos == 1:
        funcoes.criacao_automatica(lista_processos)
        flag_principal = Escalonamento_Processos.rodar_algoritmo(lista_processos)   

    elif criacao_processos == 2:
        funcoes.criacao_manual(lista_processos)
        flag_principal = Escalonamento_Processos.rodar_algoritmo(lista_processos)

    else:
        print('\nEscolha uma opção válida!\n')