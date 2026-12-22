const campoSenha = document.getElementById("password");
const bar = document.getElementById("bar");
const label = document.getElementById("label");
const lengthInput = document.getElementById("length");
const lengthValor = document.getElementById("len-value");

const verifyBar = document.getElementById("verify_bar");
const resultadoVerificador = document.getElementById("resultado-verificador");
const formVerificar = document.getElementById("form-verificar");
const testInput = document.getElementById("test");

function showStrength(score, text, targetBar =bar, targetLabel = label) {
    if (targetBar) {
        targetBar.className = "bar s" + score;
    }
    if (targetLabel) {
        targetLabel.className = "label s" + score;
        targetLabel.textContent = text;
    }
}

async function generate() {
    const params = new URLSearchParams({
        lenght: lengthInput.value,
        Minusculas: document.getElementById("lower").checked ? 1 : 0,
        Maiusculas: document.getElementById("upper").checked ? 1 : 0,
        Digitos: document.getElementById("digits").checked ? 1 : 0,
        Simbolos: document.getElementById("symbols").checked ? 1 : 0,
    });
    const response = await fetch("/api/gerarsenha?" + params.toString(), {
        method: "POST",
    });
    const data = await response.json();

    if (campoSenha) campoSenha.value = data.senha;
    showStrength(data.score, "Força da senha: " + data.etiqueta);
}

async function AvaliarSenha(value) {
    const response = await fetch("/api/verificar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body:JSON.stringify({ senha: value }),
    });
    const data = await response.json();
    showStrength(data.score,
        "Força da senha: " +data.etiqueta,
        verifyBar,
        resultadoVerificador
    );
}

if (lengthInput && lengthValor) {
    lengthInput.addEventListener("input", function () {
     lengthValor.textContent = lengthInput.value;
    });
}

const formGerar = document.querySelector('form[method="POST"]');
if (formGerar) {
    formGerar.addEventListener("submit", function (e) {
        e.preventDefault();
        generate();
    });
}

const btnCopiar = document.getElementById("copy");
if (btnCopiar && campoSenha) {
    btnCopiar.addEventListener("click", function () {
        navigator.clipboard.writeText(campoSenha.value);
        this.textContent =  "copiado!";
        setTimeout(() => (this.textContent = "Copiar"), 1200);
    });
}

if (formVerificar && testInput) {
    formVerificar.addEventListener("submit", function (e) {
        e.preventDefault();
        AvaliarSenha(testInput.value);
    });
}