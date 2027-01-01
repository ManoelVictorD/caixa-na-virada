# Auditoria especializada: Caixa na Virada

Reauditoria de 2026-12-31 sobre a árvore resultante desta correção,
com evidência executada nesta passada: suíte Python, estados no
núcleo JS, contrato e frescor, fuzz, mutação, orçamento de
performance, lint de design, auto-teste de links e axe-core sobre a
página montada. O QA visual em navegador real roda no CI, no job
visual, com screenshot das três larguras como artefato.

- AUD-01 design e personalidade: PASSA. Identidade própria de papel
  pautado de fechamento, fundo creme e laranja de carimbo em
  `assets/style.css`, conferida pelo lint de design
  `node scripts/design-lint.mjs` que reprova a paleta proibida e
  exige pt-BR responsivo, sem arquétipo genérico de painel.
- AUD-02 layout visual: PASSA. Screenshot desktop 1440, tablet 834 e
  celular 390 no job visual, rubrica de overflow zero, rótulos
  presentes e baseline estrutural versionada em
  `tests/visual-baselines/estrutura.json` comparada com tolerância
  de 1,5 px por `scripts/qa_visual.py`.
- AUD-03 ux e navegação: PASSA. Percurso exercido de colar a
  carteira, calcular, apagar e errar o valor, com estados
  carregando, vazio e erro, foco visível e altura reservada do
  resultado em `assets/app.js` e `assets/style.css`.
- AUD-04 acessibilidade e performance: PASSA. axe-core com zero
  violação critical ou serious sobre a página montada nesta
  passada e cobrado nas 3 larguras no CI, contraste do texto sobre
  creme e branco, budget medido por `scripts/perf_budget.py` com
  vitrine de cerca de 12 KB e núcleo abaixo de 50 ms por chamada.
- AUD-05 front e código: PASSA. Console silencioso cobrado por
  `scripts/console_check.py`, zero innerHTML provado pelo teste de
  contrato, estado da tela em máquina simples de quatro estados e
  `node --check assets/app.js` limpo nesta passada.
- AUD-06 back, dados e segurança: PASSA. Validação de tipo, faixa e
  finitude em `src/caixa_virada.py`, injeção de marcação impossível
  por textContent, fuzz de 3000 entradas sem exceção fora do
  contrato, CodeQL e Semgrep no CI e frescor até 2027-02-28.
- AUD-07 full-stack, contrato e integração: PASSA, com teste do fluxo ponta a ponta e evidência executada nesta passada. Fluxo ponta a
  ponta da carteira CSV em `src/automacao.py` até o total da
  transição, mesmo resultado na interface provado por
  `scripts/test_estados.mjs`, e contrato de conteúdo e frescor em
  `scripts/quality.py` verde nesta passada.
- AUD-08 arsenal e referências aplicadas: PASSA, com evidência nomeada de referência para decisão em cada item. Referências de
  automação de fluxo e pipeline repetível aplicadas com evidência
  em `docs/ESPECIALISTAS.md`, ligando n8n e Airflow às decisões de
  `src/automacao.py` e do relatório por cliente, sem coleção solta.
- AUD-09 cético, refutação e segunda verificação: PASSA. Tentativas
  de refutação executadas nesta passada: carteira vazia, valor
  negativo, valor em texto, link quebrado no auto-teste de
  `scripts/check-links.py` e mutante dirigido, todos reprovados ou
  tratados como o contrato manda, com a suíte de 8 testes verde.
