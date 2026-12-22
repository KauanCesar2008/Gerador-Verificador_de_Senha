import secrets
import string

from flask import Flask, jsonify, request,render_template

app = Flask(__name__)

MINUSCULAS = string.ascii_lowercase
MAIUSCULAS = string.ascii_uppercase
DIGITOS = string.digits
SIMBOLOS = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

def Criador_Senha(lenght, use_lower, use_upper, use_digits, use_symbols):
    pool = ""
    required = []
    if use_lower:
        pool += MINUSCULAS
        required.append(secrets.choice(MINUSCULAS))
    if use_upper:
        pool += MAIUSCULAS
        required.append(secrets.choice(MAIUSCULAS))
    if use_digits:
        pool += DIGITOS
        required.append(secrets.choice(DIGITOS))
    if use_symbols:
        pool += SIMBOLOS
        required.append(secrets.choice(SIMBOLOS))

    if not pool:
        pool = MINUSCULAS
        required.append(secrets.choice(MINUSCULAS))
    restante = [secrets.choice(pool) for _ in range(lenght - len(required))]
    caracteres = required + restante
    secrets.SystemRandom().shuffle(caracteres)

    return ''.join(caracteres)


def AvaliarSenha(senha):
    score = 0
    if len(senha) >= 16:
        score += 1
    if any(c.isupper() for c in senha)and any(c.islower() for c in senha):
        score += 1
    if any(c.isdigit() for c in senha):
        score += 1
    if any(c in SIMBOLOS for c in senha):
        score += 1
    etiquetas = ["muito Fraca", "Fraca", "Média", "Forte", "Muito Forte"]    
    return score, etiquetas[score]

@app.route('/', methods=["GET", "POST"])
def home():
    senha = Criador_Senha(16, True, True, True, True)
    score, etiqueta = AvaliarSenha(senha)
    return render_template('index.html', senha=senha, score=score, etiqueta=etiqueta)

@app.route("/api/gerarsenha", methods=["GET", "POST"])
def api_gerarsenha():
    length = max(8, min(32, request.args.get("lenght",16, type=int)))
    senha = Criador_Senha(
        length,
        request.args.get("Minusculas") == "1",
        request.args.get("Maiusculas") == "1",
        request.args.get("Digitos") == "1",
        request.args.get("Simbolos") == "1"

    )
    score, etiqueta = AvaliarSenha(senha)
    return jsonify({"senha": senha, "score": score, "etiqueta": etiqueta})

@app.route("/api/verificar", methods=["POST"])
def api_verificar():
    data = request.get_json(silent=True) or  {}
    score, etiqueta = AvaliarSenha(str(data.get("senha", "")))
    return jsonify(score = score, etiqueta = etiqueta)

if __name__ == '__main__':
    app.run(port=5000)