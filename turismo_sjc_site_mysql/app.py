from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "troque-esta-chave-por-uma-chave-secreta"

# Ajuste estes dados para serem iguais aos da sua conexão no MySQL Workbench.
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",
    "connection_timeout": 5
}
NOME_BANCO = "turismo_sjc"


def conectar_db():
    config = DB_CONFIG.copy()
    config["database"] = NOME_BANCO
    return mysql.connector.connect(**config)


def preparar_banco():
    """Cria o banco e a tabela caso ainda não existam."""
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS `{NOME_BANCO}` "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    cursor.close()
    conn.close()

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interessados (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(150) NOT NULL,
            email VARCHAR(190) NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()

        if not nome or not email:
            flash("Preencha seu nome e seu e-mail.", "erro")
            return render_template("formulario.html")

        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO interessados (nome, email) VALUES (%s, %s)",
            (nome, email)
        )
        conn.commit()
        cursor.close()
        conn.close()

        flash("Cadastro salvo no MySQL com sucesso!", "sucesso")
        return redirect(url_for("lista"))

    return render_template("formulario.html")


@app.route("/lista")
def lista():
    conn = conectar_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, nome, email, data_cadastro "
        "FROM interessados ORDER BY id DESC"
    )
    interessados = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("lista.html", interessados=interessados)




if __name__ == "__main__":
    try:
        preparar_banco()
        print(f"Banco MySQL '{NOME_BANCO}' e tabela 'interessados' prontos.")
        app.run(debug=True)
    except Error as erro:
        print("\nNao foi possivel conectar ao MySQL.")
        print("Confira host, porta, usuario e senha.")
        print(f"Detalhes: {erro}")


