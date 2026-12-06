from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def pagina_principale():
    return render_template("paginaprincipale.html")

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/<nome_pagina>")
def mostra_pagina(nome_pagina):
    return render_template(f"{nome_pagina}.html")

if __name__ == "__main__":
    app.run(debug=True)