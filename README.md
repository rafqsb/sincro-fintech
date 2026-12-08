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

## Recompilar o Tailwind (opcional)

```bash
npx @tailwindcss/cli -i src/input.css -o css/tailwind.css
```
