/*
  Teste de responsividade do $INCRO com navegador de verdade (Playwright).

  Abre o index.html direto do disco (file://), como o professor vai abrir,
  em tamanho de desktop e de celular, e confere:
    - nenhum arquivo falhou ao carregar e não há erro no console;
    - não existe rolagem lateral (layout não estoura a tela);
    - menu lateral no desktop e barra no topo no celular;
    - tabela normal no desktop e lista de cartões no celular.
  Salva um print de cada tamanho em tests/prints/.

  Como rodar:
    npm install
    npx playwright install chromium
    npm test
*/
import { chromium } from 'playwright';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const pagina = pathToFileURL(path.join(raiz, 'index.html')).href;
const pastaPrints = path.join(raiz, 'tests', 'prints');
fs.mkdirSync(pastaPrints, { recursive: true });

const tamanhos = [
  { nome: 'desktop', largura: 1440, altura: 900, celular: false },
  { nome: 'celular', largura: 390, altura: 844, celular: true },
];

const falhas = [];
const checar = (cond, msg) => { if (!cond) falhas.push(msg); };

const navegador = await chromium.launch();

for (const t of tamanhos) {
  const aba = await navegador.newPage({ viewport: { width: t.largura, height: t.altura } });
  const errosConsole = [];
  const arquivosFalhos = [];
  aba.on('console', (m) => m.type() === 'error' && errosConsole.push(m.text()));
  aba.on('requestfailed', (r) => arquivosFalhos.push(r.url()));

  await aba.goto(pagina);

  const medidas = await aba.evaluate(() => {
    const menu = document.querySelector('aside').getBoundingClientRect();
    const cabecalhoTabela = getComputedStyle(document.querySelector('.tabela thead')).display;
    // Prova que cada CSS foi aplicado: fundo vem do tailwind.css, borda arredondada do style.css
    const cssCarregados =
      (getComputedStyle(document.body).backgroundColor === 'rgb(244, 244, 241)' ? 1 : 0) +
      (getComputedStyle(document.querySelector('.cartao')).borderRadius === '14px' ? 1 : 0);
    return {
      larguraPagina: document.documentElement.scrollWidth,
      menuLargura: menu.width,
      menuAltura: menu.height,
      cabecalhoTabela,
      cssCarregados,
    };
  });

  const p = `[${t.nome} ${t.largura}px]`;
  checar(arquivosFalhos.length === 0, `${p} arquivos não carregaram: ${arquivosFalhos.join(', ')}`);
  checar(errosConsole.length === 0, `${p} erros no console: ${errosConsole.join(' | ')}`);
  checar(medidas.cssCarregados === 2, `${p} esperava 2 CSS carregados, veio ${medidas.cssCarregados}`);
  checar(medidas.larguraPagina <= t.largura, `${p} rolagem lateral: página tem ${medidas.larguraPagina}px`);

  if (t.celular) {
    checar(medidas.menuLargura === t.largura, `${p} menu deveria ocupar a largura toda (barra no topo)`);
    checar(medidas.cabecalhoTabela === 'none', `${p} tabela deveria virar cartões (cabeçalho escondido)`);
  } else {
    checar(medidas.menuLargura < 300, `${p} menu deveria ser uma coluna lateral estreita`);
    checar(medidas.cabecalhoTabela !== 'none', `${p} tabela deveria mostrar o cabeçalho`);
  }

  await aba.screenshot({ path: path.join(pastaPrints, `${t.nome}.png`), fullPage: true });
  await aba.close();
}

await navegador.close();

if (falhas.length) {
  console.error(`FALHOU (${falhas.length} problema(s)):`);
  falhas.forEach((f) => console.error('  ✗', f));
  process.exit(1);
}
console.log(`OK: desktop e celular passaram. Prints em tests/prints/`);
