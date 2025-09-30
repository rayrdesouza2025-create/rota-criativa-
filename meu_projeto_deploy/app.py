from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

ARQUIVO = "inscricoes.csv"

# Garante que o arquivo existe e tem cabeçalho
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["Nome", "Data de Nascimento", "E-mail", "Telefone", "Sexo", "Nome Social"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inscricao", methods=["POST"])
def inscricao():
    nome = request.form.get("nome")
    data_nasc = request.form.get("dataNasc")
    email = request.form.get("email")
    telefone = request.form.get("telefone")
    sexo = request.form.get("sexo")
    nome_social = request.form.get("nomeSocial")

    # Salva no CSV
    with open(ARQUIVO, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([nome, data_nasc, email, telefone, sexo, nome_social])

    return redirect("/")  # Redireciona para a página inicial após salvar

if __name__ == "__main__":
    app.run(debug=True)
