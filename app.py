from flask import Flask, render_template, request
from classes.jogo import Jogo

app = Flask(__name__)

jogo = Jogo()


@app.route("/", methods=["GET", "POST"])
def inicio():

    if request.method == "POST":

        if request.form.get("reiniciar"):
            jogo.reiniciar()

        else:
            escolha = request.form.get("escolha")

            if escolha in ["pedra", "papel", "tesoura"]:
                if jogo.jogador.pontuacao < 5 and jogo.computador.pontuacao < 5:
                    jogo.jogar(escolha)

    return render_template(
        "index.html",
        jogadorresultado=jogo.jogador.pontuacao,
        computadorresultado=jogo.computador.pontuacao,
        escolha_jogador=jogo.jogador.escolha,
        escolha_computador=jogo.computador.escolha,
        resultado=jogo.resultado
    )


if __name__ == "__main__":
    app.run(debug=True)