from flask import Flask, render_template

app = Flask(__name__)

SQUADRE = {
    "roma": {
        "nome": "Roma",
        "logo": "logoroma.webp",
        "route": "roma",
        "giocatori": [
            {"nome": "Pisilli", "cognome": "Pisilli", "eta": 22, "presenze": 0, "gol": 0, "assist": 0, "foto": "pisilli.webp", "route": "pisilli"},
            {"nome": "Lulli", "cognome": "Lulli", "eta": 19, "presenze": 0, "gol": 0, "assist": 0, "foto": "lulli.webp", "route": "lulli"},
            {"nome": "Arena", "cognome": "Arena", "eta": 18, "presenze": 0, "gol": 0, "assist": 0, "foto": "arena.webp", "route": "arena"},
            {"nome": "Ghilardi", "cognome": "Ghilardi", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "ghilardi.webp", "route": "ghilardi"},
        ]
    },
    "milan": {
        "nome": "Milan",
        "logo": "milan.webp",
        "route": "milan",
        "giocatori": [
            {"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},
        ]
    },
    "juventus": {
        "nome": "Juventus",
        "logo": "juve.svg",
        "route": "juventus",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    },
    "napoli": {
        "nome": "Napoli",
        "logo": "napoli.webp",
        "route": "napoli",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    },
    "fiorentina": {
        "nome": "Fiorentina",
        "logo": "fiorentina.webp",
        "route": "fiorentina",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    },
    "lazio": {
        "nome": "Lazio",
        "logo": "lazio.webp",
        "route": "lazio",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    },
    "atalanta": {
        "nome": "Atalanta",
        "logo": "atalanta.webp",
        "route": "atalanta",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    },
    "como": {
        "nome": "Como",
        "logo": "como.webp",
        "route": "como",
        "giocatori": [{"nome": "Comotto", "cognome": "Comotto", "eta": 21, "presenze": 0, "gol": 0, "assist": 0, "foto": "comotto.webp", "route": "comotto"},]
    }
}


@app.route("/")
def pagina_principale():
    return render_template("paginaprincipale.html", squadre=SQUADRE.values())


@app.route("/roma")
def roma():
    return render_template("squadra.html", squadra=SQUADRE["roma"])

@app.route("/milan")
def milan():
    return render_template("squadra.html", squadra=SQUADRE["milan"])

@app.route("/juventus")
def juventus():
    return render_template("squadra.html", squadra=SQUADRE["juventus"])

@app.route("/napoli")
def napoli():
    return render_template("squadra.html", squadra=SQUADRE["napoli"])

@app.route("/fiorentina")
def fiorentina():
    return render_template("squadra.html", squadra=SQUADRE["fiorentina"])

@app.route("/lazio")
def lazio():
    return render_template("squadra.html", squadra=SQUADRE["lazio"])

@app.route("/atalanta")
def atalanta():
    return render_template("squadra.html", squadra=SQUADRE["atalanta"])

@app.route("/como")
def como():
    return render_template("squadra.html", squadra=SQUADRE["como"])


@app.route("/pisilli")
def pisilli():
    return render_template("giocatore.html", giocatore=SQUADRE["roma"]["giocatori"][0], squadra=SQUADRE["roma"])

@app.route("/lulli")
def lulli():
    return render_template("giocatore.html", giocatore=SQUADRE["roma"]["giocatori"][1], squadra=SQUADRE["roma"])

@app.route("/arena")
def arena():
    return render_template("giocatore.html", giocatore=SQUADRE["roma"]["giocatori"][2], squadra=SQUADRE["roma"])

@app.route("/ghilardi")
def ghilardi():
    return render_template("giocatore.html", giocatore=SQUADRE["roma"]["giocatori"][3], squadra=SQUADRE["roma"])

@app.route("/comotto")
def comotto():
    return render_template("giocatore.html", giocatore=SQUADRE["milan"]["giocatori"][0], squadra=SQUADRE["milan"])

if __name__ == "__main__":
    app.run(debug=True)