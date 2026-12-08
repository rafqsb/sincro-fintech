# $INCRO — Fintech de Sincronização Financeira

Tela **Meu painel** do projeto Fintech (FIAP · ADS · Fase 4), recriada a partir do protótipo da Fase 2 com **HTML + CSS + Tailwind CSS**.

A $INCRO paga uma obrigação que vence antes de um recebimento futuro verificável e recupera o valor quando esse recebimento entra.

## Como abrir

Dê dois cliques em `index.html`. Não precisa de internet nem de servidor: o Tailwind já está compilado em `css/tailwind.css`.

## Estrutura

```
index.html          → estrutura da tela (só HTML, sem JavaScript)
css/tailwind.css    → Tailwind CSS v4 compilado (utilitários usados na página)
css/style.css       → componentes próprios: cartões, menu, selos, gráfico, tabela responsiva
src/input.css       → fonte do Tailwind com os tokens de cor da identidade $INCRO
img/favicon.svg     → ícone da aba
```

## Identidade visual

| Token | Cor | Uso |
|---|---|---|
| grafite | `#232323` | menu lateral, cartão de destaque |
| papel | `#F4F4F1` | fundo |
| menta | `#00C49A` | marca, ações, barras do gráfico |
| menta-escuro | `#00876A` | valores confirmados, links |

## Responsividade

- **Desktop (≥ 1024px):** menu lateral fixo, indicadores em 3 colunas, gráfico ao lado do cartão de ação.
- **Celular:** menu vira barra superior com rolagem horizontal, cartões empilhados, tabela vira lista de cartões.

## Testes

A cada push, o GitHub Actions roda dois testes (aba **Actions** do repositório):

| Teste | O que confere | Critério da atividade |
|---|---|---|
| `tests/check_estrutura.py` | arquivos referenciados existem; sem `<style>`, `style=""` ou `<script>` no HTML; classes do Tailwind compiladas | Funcionamento, separação HTML/CSS, Tailwind |
| `tests/responsivo.mjs` | abre o `index.html` num navegador real em 1440px e 390px: sem arquivo faltando, sem erro, sem rolagem lateral, menu e tabela mudando de forma | Funcionamento e responsividade |

Os prints de desktop e celular ficam salvos em cada execução (artefato **prints**).

Para rodar no seu computador:

```bash
python tests/check_estrutura.py      # só precisa de Python
npm install && npx playwright install chromium
npm test                             # precisa de Node.js
```

## Recompilar o Tailwind (opcional)

```bash
npx @tailwindcss/cli -i src/input.css -o css/tailwind.css
```
