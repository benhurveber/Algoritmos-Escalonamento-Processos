class Processo():
    def __init__(self, tempo_execucao, tempo_chegada, prioridade):
        self.tempo_execucao = tempo_execucao
        self.tempo_restante = tempo_execucao
        self.tempo_chegada = tempo_chegada
        self.pioridade = prioridade
        self.tempo_espera = 0