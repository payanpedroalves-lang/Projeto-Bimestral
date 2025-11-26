// CADASTRAR
function cadastrar() {
  const nome = document.getElementById("nome").value;
  const gmail = document.getElementById("gmail").value;
  const senha = document.getElementById("senha").value;

  fetch("/cadastro", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nome, gmail, senha })
  })
  .then(res => res.json())
  .then(() => {
    alert("Cadastro realizado com sucesso!");
    window.location.href = "/entrar";
  })
  .catch(err => console.error("Erro:", err));
}

// CONSULTAR
function consultarContas() {
  fetch("/cadastros")
    .then(res => res.json())
    .then(lista => {
      const ul = document.getElementById("listaContas");
      ul.innerHTML = "";

      lista.forEach(u => {
        const li = document.createElement("li");
        li.innerHTML = `
          ${u.gmail}
          <button onclick="excluirConta(${u.id})" class="btn-delete">Excluir</button>
        `;
        ul.appendChild(li);
      });

      document.querySelector("#cadastro").hidden = true;
      document.querySelector("#consultar").hidden = false;
    });
}

// EXCLUIR
function excluirConta(id) {
  fetch(`/excluir/${id}`, { method: "DELETE" })
    .then(res => res.json())
    .then(() => {
      alert("Usuário excluído com sucesso!");
      consultarContas();
    });
}
