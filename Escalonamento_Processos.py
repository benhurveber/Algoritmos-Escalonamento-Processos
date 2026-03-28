class Escalonamento_Processos():

    @classmethod
    def rodar_algoritmo(self, lista_processos):
        flag_algoritmo = True
        while flag_algoritmo:
            escolha_algoritmo = int(input('\nQual algoritmo de escalonamento deseja utilizar?\n[1] FCFS\n[8] Popular processos novamente\n[9] Sair\nEscolha: '))
            if escolha_algoritmo == 1:
                tempo = 1
                tempo_espera = 0
                tempo_espera_total = 0

                print('')

                for indice, processo in enumerate(lista_processos):
                    processo.tempo_espera = tempo_espera
                    tempo_espera += processo.tempo_execucao
                    while processo.tempo_restante > 0:
                        print(f'Tempo[{tempo}]: Processo[{indice}] - Restante = {processo.tempo_restante - 1}')
                        tempo += 1
                        processo.tempo_restante -= 1

                print('')

                for indice, processo in enumerate(lista_processos):
                    print(f'Processo[{indice}]: Tempo de espera = {processo.tempo_espera}')
                    tempo_espera_total += processo.tempo_espera

                tempo_medio_espera = tempo_espera_total / len(lista_processos)
                print(f'\nTempo médio de espera: {tempo_medio_espera:.1f}')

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