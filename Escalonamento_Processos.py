class Escalonamento_Processos():

    @classmethod
    def rodar_algoritmo(self, lista_processos):

        def restauracao_backup():
            for processo in lista_processos:
                processo.restaurar_backup()

        flag_algoritmo = True
        while flag_algoritmo:
            for indice, processo in enumerate(lista_processos):
                processo.posicao = indice

            escolha_algoritmo = int(input('\nQual opção deseja utilizar?\n[1] FCFS\n[2] SJF Preemptivo\n[3] SJF Não Preemptivo\n[4] Prioridade Preemptivo\n[5] Prioridade Não Preemptivo\n[6] Round Robin\n[7] Imprime lista de processos\n[8] Popular processos novamente\n[9] Sair\nEscolha: '))
            if escolha_algoritmo == 1:
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                print('')

                for processo in lista_processos:
                    processo.tempo_espera = tempo_espera
                    tempo_espera += processo.tempo_execucao
                    while processo.tempo_restante > 0:
                        print(f'Tempo[{tempo}]: Processo[{processo.posicao}] - Restante = {processo.tempo_restante - 1}')
                        tempo += 1
                        processo.tempo_restante -= 1

                print('')

                for processo in lista_processos:
                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()

            elif escolha_algoritmo == 2:
                print('')
                flag_sjf = True
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                while flag_sjf:
                    contador_processos_finalizados = 0

                    for processo in lista_processos:
                        if processo.tempo_restante == 0:
                            contador_processos_finalizados += 1
                            if processo.tempo_finalizacao is None:
                                processo.tempo_finalizacao = tempo

                    if contador_processos_finalizados == len(lista_processos):
                        flag_sjf = False

                    else:
                        lista_processos_prontos = []
                        lista_processos_ordenada = sorted(lista_processos, key=lambda processo: processo.tempo_restante)

                        for processo in lista_processos_ordenada:
                            if (processo.tempo_chegada <= tempo) and (processo.tempo_restante > 0):
                                lista_processos_prontos.append(processo)

                        if lista_processos_prontos:
                            menor_tempo_pronto = min(lista_processos_prontos, key=lambda processo: processo.tempo_restante).tempo_restante
                            for processo in lista_processos_prontos:
                                if processo.tempo_restante == menor_tempo_pronto:
                                    print(f'Tempo[{tempo}]: Processo[{processo.posicao}] - Restante = {processo.tempo_restante - 1}')
                                    tempo += 1
                                    processo.tempo_restante -= 1
                                    break
                                else:
                                    tempo += 1

                        else:
                            print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                            tempo += 1

                print('')

                for processo in lista_processos:
                    turnaround = processo.tempo_finalizacao - processo.tempo_chegada
                    processo.tempo_espera = turnaround - processo.tempo_execucao

                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()
                
            elif escolha_algoritmo == 3:
                print('')
                flag_sjf = True
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                lista_processos_ordenada = sorted(lista_processos, key=lambda processo: processo.tempo_restante)
                while flag_sjf:
                    contador_processo_pronto = 0
                    contador_processos_finalizados = 0

                    for processo in lista_processos:
                        if processo.tempo_restante == 0:
                            contador_processos_finalizados += 1

                    if contador_processos_finalizados == len(lista_processos):
                        flag_sjf = False

                    else:
                        for processo in lista_processos_ordenada:
                            if (processo.tempo_chegada <= tempo) and (processo.tempo_restante > 0):
                                contador_processo_pronto += 1
                                processo.tempo_espera = tempo - processo.tempo_chegada
                                while processo.tempo_restante > 0:
                                    print(f'Tempo[{tempo}]: Processo[{processo.posicao}] - Restante = {processo.tempo_restante - 1}')
                                    tempo += 1
                                    processo.tempo_restante -= 1
                                break
                        if contador_processo_pronto == 0:
                            print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                            tempo += 1

                print('')

                for processo in lista_processos:
                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()

            elif escolha_algoritmo == 4:
                print('')
                flag_prioridade = True
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                while flag_prioridade:
                    contador_processos_finalizados = 0

                    for processo in lista_processos:
                        if processo.tempo_restante == 0:
                            contador_processos_finalizados += 1
                            if processo.tempo_finalizacao is None:
                                processo.tempo_finalizacao = tempo

                    if contador_processos_finalizados == len(lista_processos):
                        flag_prioridade = False

                    else:
                        lista_processos_prontos = []

                        for processo in lista_processos:
                            if (processo.tempo_chegada <= tempo) and (processo.tempo_restante > 0):
                                lista_processos_prontos.append(processo)

                        if lista_processos_prontos:
                            maior_prioridade_pronto = max(lista_processos_prontos, key=lambda processo: processo.prioridade).prioridade
                            for processo in lista_processos_prontos:
                                if processo.prioridade == maior_prioridade_pronto:
                                    print(f'Tempo[{tempo}]: Processo[{processo.posicao}] - Restante = {processo.tempo_restante - 1}')
                                    tempo += 1
                                    processo.tempo_restante -= 1
                                    break

                        else:
                            print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                            tempo += 1

                print('')

                for processo in lista_processos:
                    turnaround = processo.tempo_finalizacao - processo.tempo_chegada
                    processo.tempo_espera = turnaround - processo.tempo_execucao

                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()

            elif escolha_algoritmo == 5:
                print('')
                flag_prioridade = True
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                while flag_prioridade:
                    contador_processo_pronto = 0
                    contador_processos_finalizados = 0

                    for processo in lista_processos:
                        if processo.tempo_restante == 0:
                            contador_processos_finalizados += 1

                    if contador_processos_finalizados == len(lista_processos):
                        flag_prioridade = False

                    else:
                        lista_processos_prontos = []

                        for processo in lista_processos:
                            if (processo.tempo_chegada <= tempo) and (processo.tempo_restante > 0):
                                lista_processos_prontos.append(processo)

                        if lista_processos_prontos:
                            maior_prioridade_pronto = max(lista_processos_prontos, key=lambda processo: processo.prioridade).prioridade

                            for processo in lista_processos_prontos:
                                if processo.prioridade == maior_prioridade_pronto:
                                    contador_processo_pronto += 1
                                    processo.tempo_espera = tempo - processo.tempo_chegada
                                    while processo.tempo_restante > 0:
                                        print(f'Tempo[{tempo}]: Processo[{processo.posicao}] - Restante = {processo.tempo_restante - 1}')
                                        tempo += 1
                                        processo.tempo_restante -= 1
                                    break

                            if contador_processo_pronto == 0:
                                print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                                tempo += 1

                        else:
                            print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                            tempo += 1

                print('')

                for processo in lista_processos:
                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()

            elif escolha_algoritmo == 6:
                print('')

                time_slice = int(input('Escolha o time slice: '))
                
                flag_rr = True
                tempo = 1
                tempo_espera_total = 0

                while flag_rr:
                    contador_processos_finalizados = 0

                    for processo in lista_processos:
                        if processo.tempo_restante == 0:
                            contador_processos_finalizados += 1
                            if processo.tempo_finalizacao is None:
                                processo.tempo_finalizacao = tempo
                                turnaround = processo.tempo_finalizacao - processo.tempo_chegada
                                processo.tempo_espera = turnaround - processo.tempo_execucao

                    if contador_processos_finalizados == len(lista_processos):
                        flag_rr = False

                    else:
                        lista_processos_prontos = []

                        for processo in lista_processos:
                            if (processo.tempo_chegada <= tempo) and (processo.tempo_restante > 0):
                                lista_processos_prontos.append(processo)

                        if lista_processos_prontos:
                            processo_da_vez = lista_processos_prontos[0]
                            tempo_limite = tempo + time_slice
                            while (tempo < tempo_limite) and (processo_da_vez.tempo_restante > 0):
                                print(f'Tempo[{tempo}]: Processo[{processo_da_vez.posicao}] - Restante = {processo_da_vez.tempo_restante - 1}')
                                tempo += 1
                                processo_da_vez.tempo_restante -= 1

                            lista_processos.remove(processo_da_vez)
                            lista_processos.append(processo_da_vez)

                        else:
                            print(f'Tempo[{tempo}]: Nenhum processo está pronto.')
                            tempo += 1

                print('')

                for processo in lista_processos:
                    print(f'Processo[{processo.posicao}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera}')

                restauracao_backup()
                            

            elif escolha_algoritmo == 7:
                print('')

                for indice, processo in enumerate(lista_processos):
                    print(f'Processo[{indice}]: Tempo de execução = {processo.tempo_execucao} - Tempo restante = {processo.tempo_restante} - Tempo de chegada = {processo.tempo_chegada} - Prioridade = {processo.prioridade}')

            elif escolha_algoritmo == 8:
                print('')
                flag_algoritmo = False
                return True

            elif escolha_algoritmo == 9:
                print('\nObrigado por utilizar nosso sistema, até breve!')
                flag_algoritmo = False
                return False

            else:
                print('\nEscolha uma opção válida!')