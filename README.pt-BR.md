# fabiohcsouza.dev

[English](README.md) · **Português**

Meu portfólio e posts do blog.

| Site | Domínio |
| --- | --- |
| Portfólio | [fabiohcsouza.dev](https://fabiohcsouza.dev) |
| Blog: textos sobre VoIP, redes, automação, desenvolvimento e IA | [blog.fabiohcsouza.dev](https://blog.fabiohcsouza.dev) |

![A home do portfólio](docs/assets/images/home-light.png)

<p>
  <img src="docs/assets/images/home-dark.png" alt="A home no tema escuro" width="49%">
  <img src="docs/assets/images/projects.png" alt="O catálogo de projetos, filtrado por categoria" width="49%">
</p>
<p>
  <img src="docs/assets/images/project-light.png" alt="A página de um projeto, com a capa" width="49%">
  <img src="docs/assets/images/lab.png" alt="Uma ferramenta do navegador com o resultado" width="49%">
</p>
<p>
  <img src="docs/assets/images/blog-home-dark.png" alt="A home do blog, com a newsletter e as categorias" width="49%">
  <img src="docs/assets/images/blog-post-light.png" alt="A ferramenta de fluxo de chamada SIP em um post" width="49%">
</p>
<p>
  <img src="docs/assets/images/home-mobile.png" alt="A home no celular" width="24%">
</p>

## O que tem nos sites

| Portfólio | |
| --- | --- |
| `/` | o trabalho primeiro: projetos em destaque (card para quem tem capa, linha para os outros), os posts mais recentes ao lado (com `BLOG=true`) |
| `/projects`, `/projects/<slug>` | o catálogo, com busca e filtros por categoria; cada projeto tem capa, galeria e lightbox |
| `/about`, `/contact`, `/privacy`, `/terms` | quem sou, contato, privacidade, termos de uso |

| Blog | |
| --- | --- |
| `/`, `/posts` | os posts mais recentes; todos os posts, com filtro por mês |
| `/category/<chave>`, `/tags`, `/timeline` | por categoria, por tag, e o arquivo por ano |
| `/posts/<slug>` | um post: sumário, código com botão de copiar, diagramas de ladder SIP, posts relacionados, curtidas; a série `sip-tools` reúne ferramentas interativas e guias para diagnosticar problemas de SIP, VoIP e redes |
| `/subscribe`, `/rss.xml`, `/atom.xml` | newsletter e feeds |

Os dois sites servem também `/sitemap.xml` (com hreflang e imagens), `/robots.txt` e imagens de compartilhamento
geradas (`/og.png`, `/og/<tipo>/<slug>.png`). O português fica em `/pt/`. Os nomes em português `/projetos`, `/sobre`,
`/servicos` e `/contato`, e o slug antigo de um projeto (`/projects/ba-manager`), redirecionam para a página atual.

Python 3.14 e FastAPI geram todas as páginas no servidor com Jinja2. Páginas, projetos e posts
são pastas de Markdown em `content/`. O SQLite guarda as mensagens de contato e a newsletter, e os e-mails saem por SMTP.

## Rodar

```bash
uv sync
```

```bash
uv run task dev
```

Abra http://portfolio.localhost:8000 e http://blog.localhost:8000 (`*.localhost` aponta para a sua máquina); o
português fica em `/pt/`. Para mudar uma configuração, ponha essa linha num `.env` (o `.env.example` lista todas, com os valores de desenvolvimento). Com Docker:
`docker compose -f docker/compose.dev.yml up --build`.

## Comandos

`uv run python -m app <comando>`

| Comando | O que faz |
| --- | --- |
| `serve [--reload]` | roda os sites |
| `leads [--last N]`, `stats` | mensagens de contato |
| `subscribers` | assinantes da newsletter |
| `export <email>`, `forget <email>` | tudo o que está guardado sobre um endereço, em JSON; apagar |
| `send-post <slug> [--send]` | manda um post publicado para os assinantes (sem `--send`, só mostra o que sairia) |
| `projects-dates` | põe em cada projeto a data do último commit no GitHub (`updated`) |
| `images` | gera cópias WebP dos PNG/JPEG de `content/`, em tamanho cheio e em 640 e 1280 px (não vão para o git; a imagem de produção as gera) |
| `i18n` | junta os textos da interface no catálogo em português |
| `purge` | aplica agora as regras de retenção de dados |

## Tarefas

`uv run task <tarefa>` (taskipy; `uv run task --list` mostra todas)

| Tarefa | O que faz |
| --- | --- |
| `dev` | roda os dois sites com reload |
| `check` | o que o CI roda, menos o `audit`: `lint`, `types`, `sec`, `templates`, `test` (os testes de lógica das ferramentas precisam do Node.js) |
| `lint`, `types`, `sec`, `templates`, `test` | Ruff, ty, Bandit, djLint e pytest, um por vez |
| `audit` | vulnerabilidades conhecidas nos pacotes instalados |
| `i18n` | junta os textos da interface no catálogo em português |
| `admin` | o admin do banco local, em http://localhost:8004 |
| `worker` | envia os e-mails da fila, quando `REDIS_URL` está definida ([desenvolvimento](docs/development.md#mail-queue)) |
| `migration "o que mudou"` | escreve a migration de uma mudança no `models.py` de uma funcionalidade |

## Estrutura

Uma pasta por funcionalidade, nas camadas do [FastAPI-boilerplate](https://github.com/benavlabs/FastAPI-boilerplate);
a [arquitetura](docs/architecture.md#layers) diz onde fica cada coisa.

## Documentação

- [Content](docs/content.md): como escrever páginas, projetos e posts (ferramentas do navegador incluídas), com imagens
- [Deploy](docs/deploy.md): produção, um site ou os dois, atualizações, backup
- [Development](docs/development.md): testes (Node para as ferramentas), tradução, banco de dados, depuração
- [Architecture](docs/architecture.md): os containers de produção, como uma requisição é atendida e onde fica cada parte do código
- [Rules](docs/business-rules.md): contato, newsletter, retenção de dados, limites
- [Privacy](docs/privacy.md): o registro da LGPD, pedidos de titulares, incidentes
- [Security](docs/security.md) · [Design](docs/design.md)
- [Backlog editorial](docs/editorial/README.md): roteiros dos posts que faltam escrever
- [Changelog](CHANGELOG.md)
- [TODO](TODO.md): o que pode vir depois (webhook, fila de envio, observabilidade)
