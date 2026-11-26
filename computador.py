import random


class Computador:

    def __init__(self):
        self.pontuacao = 0
        self.escolha = None

    def escolher(self):
        opcoes = ["pedra", "papel", "tesoura"]
        self.escolha = random.choice(opcoes)
        return self.escolha

    def ganhar_ponto(self):
        self.pontuacao += 1

    def reiniciar(self):
        self.pontuacao = 0
        self.escolha = None