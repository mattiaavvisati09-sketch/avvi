from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def pagina_principale():
    return render_template("paginaprincipale.html")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/")
def giocatori():
    return render_template("arena.html")

@app.route("/")
def squadre():
    return render_template("atalanta.html")


if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)