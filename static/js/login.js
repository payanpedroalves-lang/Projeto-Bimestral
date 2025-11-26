function login() {
  const gmail = document.getElementById("gmail").value;
  const senha = document.getElementById("senha").value;

  fetch("/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ gmail: gmail, senha: senha })
  })
  .then(r => r.json())
  .then(d => {
      if (d.mensagem) {
          window.location.href = "/streaming";
      } else {
          alert("Email ou senha incorretos");
      }
  });
}
