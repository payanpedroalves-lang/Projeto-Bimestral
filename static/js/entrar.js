// entrar.js - login via backend + listar/excluir (usa rotas relativas)

document.addEventListener('DOMContentLoaded', () => {
    const btnEntrar = document.getElementById('btnEntrar');
    if (btnEntrar) btnEntrar.addEventListener('click', fazerLogin);
  
    const btnExcluirUsuarios = document.getElementById('btnExcluirUsuarios');
    if (btnExcluirUsuarios) btnExcluirUsuarios.addEventListener('click', carregarUsuarios);
  });
  
  async function fazerLogin(e) {
    e?.preventDefault?.();
    const gmail = document.getElementById('gmail')?.value?.trim();
    const senha = document.getElementById('senha')?.value;
  
    if (!gmail || !senha) {
      alert('Preencha todos os campos.');
      return;
    }
  
    try {
      const res = await fetch('/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ gmail, senha })
      });
  
      let json = {};
      try { json = await res.json(); } catch(e){}
  
      if (!res.ok) {
        alert(json.erro || 'Email ou senha incorretos.');
        return;
      }
  
      // login ok
      window.location.href = '/streaming';
    } catch (err) {
      console.error(err);
      alert('Erro ao conectar com o servidor.');
    }
  }
  
  // LISTAR + EXCLUIR
  async function carregarUsuarios() {
    const divLista = document.getElementById('listaUsuarios');
    if (!divLista) return;
    divLista.innerHTML = 'Carregando usuários...';
  
    try {
      const res = await fetch('/cadastros');
      if (!res.ok) throw new Error('Erro ao buscar usuários');
      const usuarios = await res.json();
  
      if (!usuarios || usuarios.length === 0) {
        divLista.innerHTML = '<p>Nenhum usuário cadastrado.</p>';
        return;
      }
  
      divLista.innerHTML = '';
      usuarios.forEach(u => {
        const item = document.createElement('div');
        item.className = 'usuario-item';
        item.innerHTML = `
          <p><strong>ID:</strong> ${u.id} — <strong>Email:</strong> ${u.gmail}</p>
          <button class="btn-excluir-user" data-id="${u.id}">Excluir</button>
        `;
        divLista.appendChild(item);
      });
  
      divLista.querySelectorAll('.btn-excluir-user').forEach(btn => {
        btn.addEventListener('click', () => {
          const id = Number(btn.getAttribute('data-id'));
          excluirUsuario(id);
        });
      });
  
    } catch (err) {
      console.error(err);
      divLista.innerHTML = '<p>Erro ao carregar usuários.</p>';
    }
  }
  
  async function excluirUsuario(id) {
    if (!confirm('Tem certeza que deseja excluir este usuário?')) return;
    try {
      const res = await fetch(`/excluir/${id}`, { method: 'DELETE' });
      let json = {};
      try { json = await res.json(); } catch(e){}
      if (!res.ok) throw new Error(json.erro || 'Erro ao excluir');
      alert(json.mensagem || 'Excluído com sucesso');
      carregarUsuarios();
    } catch (err) {
      console.error(err);
      alert('Erro ao excluir usuário.');
    }
  }
  