class Jogador:

    def __init__(self):
        self.pontuacao = 0
        self.escolha = None

    def escolher(self, escolha):
        self.escolha = escolha

    def ganhar_ponto(self):
        self.pontuacao += 1

    def reiniciar(self):
        self.pontuacao = 0
        self.escolha = None