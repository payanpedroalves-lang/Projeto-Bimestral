from rede import session
from modelo import Filme

filmes = [
    Filme(
        titulo="Avatar",
        genero="Ficção Científica",
        data="2009",
        descricao="Um ex-fuzileiro se envolve em uma batalha pela sobrevivência do povo Na'vi no planeta Pandora.",
        link="https://www.disneyplus.com/avatar"
    ),
    Filme(
        titulo="Batman: O Cavaleiro das Trevas",
        genero="Ação / Crime",
        data="2008",
        descricao="Batman enfrenta o Coringa em uma batalha moral pelo destino de Gotham.",
        link="https://www.max.com/batman-the-dark-knight"
    ),
    Filme(
        titulo="Homem-Aranha: Sem Volta para Casa",
        genero="Ação / Herói",
        data="2021",
        descricao="Peter Parker lida com o multiverso após sua identidade ser revelada ao mundo.",
        link="https://www.disneyplus.com/spider-man-no-way-home"
    ),
    Filme(
        titulo="Divertida Mente",
        genero="Animação / Família",
        data="2015",
        descricao="As emoções de uma menina precisam trabalhar juntas para superar uma mudança traumática.",
        link="https://www.disneyplus.com/inside-out"
    ),
    Filme(
        titulo="O Rei Leão",
        genero="Animação / Aventura",
        data="1994",
        descricao="Simba precisa assumir seu destino como rei após a tragédia na família.",
        link="https://www.disneyplus.com/the-lion-king"
    ),
    Filme(
        titulo="It: A Coisa",
        genero="Terror",
        data="2017",
        descricao="Um grupo de crianças enfrenta uma entidade maligna que assume a forma de um palhaço.",
        link="https://www.max.com/it"
    ),
    Filme(
        titulo="Pantera Negra",
        genero="Ação / Herói",
        data="2018",
        descricao="T'Challa retorna a Wakanda para assumir o trono e proteger seu povo.",
        link="https://www.disneyplus.com/black-panther"
    ),
    Filme(
        titulo="Os Vingadores: Ultimato",
        genero="Ação / Herói",
        data="2019",
        descricao="Os heróis restantes se unem para reverter os efeitos do estalo de Thanos.",
        link="https://www.disneyplus.com/avengers-endgame"
    ),
    Filme(
        titulo="A Freira",
        genero="Terror",
        data="2018",
        descricao="Um padre e uma noviça investigam um caso macabro envolvendo um espírito demoníaco.",
        link="https://www.max.com/the-nun"
    ),
    Filme(
        titulo="Shrek",
        genero="Animação / Comédia",
        data="2001",
        descricao="Um ogro rabugento embarca em uma aventura inesperada para salvar uma princesa.",
        link="https://www.netflix.com/title/60020686"
    ),
    Filme(
        titulo="Top Gun: Maverick",
        genero="Ação",
        data="2022",
        descricao="Após anos como piloto, Maverick retorna para treinar uma nova geração de aviadores.",
        link="https://www.paramountplus.com/top-gun-maverick"
    ),
    Filme(
        titulo="O Resgate do Soldado Ryan",
        genero="Guerra / Drama",
        data="1998",
        descricao="Soldados precisam resgatar o último irmão sobrevivente de uma família durante a Segunda Guerra Mundial.",
        link="https://www.netflix.com/title/218638"
    ),
    Filme(
        titulo="Corra!",
        genero="Suspense / Terror",
        data="2017",
        descricao="Um jovem negro descobre segredos terríveis na família da namorada.",
        link="https://www.netflix.com/title/80149256"
    ),
    Filme(
        titulo="O Poderoso Chefão",
        genero="Crime / Drama",
        data="1972",
        descricao="A história da família mafiosa Corleone e da ascensão de Michael ao poder.",
        link="https://www.paramountplus.com/the-godfather"
    ),
    Filme(
        titulo="O Menino do Pijama Listrado",
        genero="Drama / Guerra",
        data="2008",
        descricao="A amizade entre dois garotos separados por um campo de concentração durante a Segunda Guerra.",
        link="https://www.netflix.com/title/70108740"
    )
]

session.add_all(filmes)
session.commit()
print("Filmes adicionados com sucesso!")
