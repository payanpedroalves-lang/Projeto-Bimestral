document.addEventListener("DOMContentLoaded", () => {
    const lista = document.getElementById("lista-filmes");
    const btnTodos = document.getElementById("btnTodos");
    const btnFavoritos = document.getElementById("btnFavoritos");

    let filmes = [];
    let favoritos = JSON.parse(localStorage.getItem("favoritos") || "[]");

    function salvarFavoritos() {
        localStorage.setItem("favoritos", JSON.stringify(favoritos));
    }

    function toggleFavorito(id) {
        if (favoritos.includes(id)) {
            favoritos = favoritos.filter(f => f !== id);
        } else {
            favoritos.push(id);
        }
        salvarFavoritos();
        render(filmes);
    }

    function render(listaFilmes) {
        lista.innerHTML = "";
        listaFilmes.forEach(filme => {
            const estrela = favoritos.includes(filme.id) ? "⭐" : "☆";

            const card = document.createElement("div");
            card.className = "filme-card";
            card.innerHTML = `
                <h3 class="filme-titulo" onclick="window.open('${filme.link}', '_blank')">
                    ${filme.titulo}
                </h3>
                <p>${filme.genero} — ${filme.data}</p>
                <p class="descricao">${filme.descricao}</p>
                <button class="btn-fav" data-id="${filme.id}">${estrela}</button>
            `;
            lista.appendChild(card);
        });

        document.querySelectorAll(".btn-fav").forEach(btn => {
            btn.onclick = () => toggleFavorito(Number(btn.dataset.id));
        });
    }

    function carregarFilmes() {
        fetch("/filmes")
            .then(r => r.json())
            .then(dados => {
                filmes = dados;
                render(filmes);
            });
    }

    btnTodos.onclick = () => render(filmes);
    btnFavoritos.onclick = () => {
        const filtrados = filmes.filter(f => favoritos.includes(f.id));
        render(filtrados);
    };

    carregarFilmes();
});
