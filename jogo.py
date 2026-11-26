from classes.jogador import Jogador
from classes.computador import Computador


class Jogo:

    def __init__(self):
        self.jogador = Jogador()
        self.computador = Computador()
        self.resultado = None

    def jogar(self, escolha_jogador):

        self.jogador.escolher(escolha_jogador)
        escolha_computador = self.computador.escolher()

        if escolha_jogador == escolha_computador:
            self.resultado = "EMPATE! Ninguém ganhou."

        elif (
            (escolha_jogador == "pedra" and escolha_computador == "tesoura") or
            (escolha_jogador == "papel" and escolha_computador == "pedra") or
            (escolha_jogador == "tesoura" and escolha_computador == "papel")
        ):
            self.resultado = "VOCÊ VENCEU! PARABÉNS!"
            self.jogador.ganhar_ponto()

        else:
            self.resultado = "COMPUTADOR VENCEU! QUE PENA, VOCÊ PERDEU!"
            self.computador.ganhar_ponto()

        return self.resultado

    def reiniciar(self):
        self.jogador.reiniciar()
        self.computador.reiniciar()
        self.resultado = None