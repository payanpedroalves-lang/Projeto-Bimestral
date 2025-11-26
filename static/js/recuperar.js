function recuperar() {
    const email = document.getElementById("emailRec").value.trim().toLowerCase();
    const users = JSON.parse(localStorage.getItem("users") || "[]");
    const user = users.find(u => u.email === email);
  
    if (!user) {
      alert("Email não encontrado!");
      return;
    }
  
    const novaSenha = Math.random().toString(36).slice(-8);
    user.senha = novaSenha;
    localStorage.setItem("users", JSON.stringify(users));
  
    alert("Nova senha gerada: " + novaSenha);
  }
  