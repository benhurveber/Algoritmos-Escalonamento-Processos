class Processo():
    def __init__(self, tempo_execucao, tempo_chegada, prioridade):
        self.tempo_execucao = tempo_execucao
        self.tempo_restante = tempo_execucao
        self.tempo_chegada = tempo_chegada
        self.prioridade = prioridade
        self.tempo_espera = 0
        self.posicao = None
        self.tempo_finalizacao = None

        self.backup()

    def backup(self):
        self.bkp_tempo_execucao = self.tempo_execucao
        self.bkp_tempo_restante = self.tempo_restante
        self.bkp_tempo_chegada = self.tempo_chegada
        self.bkp_prioridade = self.prioridade
        self.bkp_posicao = self.posicao

    def restaurar_backup(self):
        self.tempo_execucao = self.bkp_tempo_execucao
        self.tempo_restante = self.bkp_tempo_restante
        self.tempo_chegada = self.bkp_tempo_chegada
        self.prioridade = self.bkp_prioridade
        self.tempo_espera = 0
        self.posicao = self.bkp_posicao

    def __repr__(self):
        return f'{self.tempo_restante}'