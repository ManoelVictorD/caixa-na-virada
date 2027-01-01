# Matriz de testes por camada: Caixa na Virada

Cada camada tem ferramenta real com comando, nunca só menção. N/A
somente por superfície inexistente, com o motivo na linha. A regra
fiscal mora em dois lados, núcleo Python e interface, e a matriz
cobra os dois.

| Camada | Técnica e ferramenta | Comando | Evidência |
|---|---|---|---|
| Unidade | unittest da regra de transição, fronteira de saldo e CSV | `python -m unittest discover -s tests` | 8 testes em `tests/` |
| Contrato | Conteúdo, frescor até 2027-02-28, sem innerHTML, sem travessão | `python scripts/quality.py` | gate de contrato no CI |
| Estados da interface | Vazio, erro e resultado no núcleo JS; carregando com skeleton no navegador | `node scripts/test_estados.mjs` e `python scripts/qa_visual.py` | CI qualidade e visual |
| Cobertura | coverage com limiar de 80% sobre `src/` | `coverage run -m unittest discover -s tests && coverage report` | `pyproject.toml` |
| Mutação | Mutante dirigido precisa morrer pela suíte | `python scripts/mutation_check.py` | job qualidade |
| Fuzz | 3000 entradas estranhas determinísticas sem exceção fora do contrato | `python scripts/fuzz_check.py` | job qualidade |
| Lint e tipos | Ruff e mypy estrito o bastante para o núcleo | `ruff check src tests scripts` e `mypy src` | job qualidade |
| Design | Identidade própria, pt-BR, responsivo, paleta proibida fora | `node scripts/design-lint.mjs` | job qualidade |
| Acessibilidade | axe-core injetado no navegador, zero critical ou serious, 3 larguras | `python scripts/qa_visual.py` após `npm ci --ignore-scripts --prefix tools-axe` | job visual |
| Regressão visual | Screenshot desktop, tablet e celular mais baseline estrutural versionada comparada com tolerância | `python scripts/qa_visual.py` | `tests/visual-baselines/estrutura.json` |
| Console | Silêncio ao abrir e interagir, escuta de console e pageerror | `python scripts/console_check.py` | job console-check |
| Performance | Orçamento de núcleo abaixo de 50 ms por chamada e vitrine abaixo de 300 KB | `python scripts/perf_budget.py` | job qualidade |
| Frescor | Validade da fonte reprova alto ao vencer | `python scripts/quality.py` | workflow frescor |
| Links íntegros | Interno, âncora, imagem e externo, com auto-teste de link quebrado | `python3 scripts/check-links.py --self-test` e `python3 scripts/check-links.py --retries 3` | workflow links-integros |
| SAST e segredos | CodeQL Python e JavaScript, Semgrep com SARIF, Gitleaks, TruffleHog | workflows `codeql.yml`, `ci.yml`, `secret-scan.yml` | CI |
| Dependências e SBOM | pip-audit, Dependabot, Socket firewall, CycloneDX, Scorecard | workflows `ci.yml`, `socket.yml`, `scorecard.yml` | CI |
| Falha de rede | Latência, corte e timeout simulados com retry limitado e degradação visível | `python3 scripts/falha-rede-check.py` | workflow links-integros |
| DAST | ZAP baseline contra a vitrine publicada, alerta alto novo reprova | workflow `zap.yml` com `.zap/rules.tsv` | semanal e a cada subida |
| Disponibilidade | Health-check horário da página e do security.txt | workflow `uptime.yml` | issue de alerta na falha |
| Canário | Presença e identidade do canário sem acessar a URL | `python scripts/canary_check.py` | workflow canary-trava |
| Rollback | Drill com RTO medido e republicação da versão anterior | `python scripts/drill_rollback.py` | job drill-rollback |
| Ataque por IA Aplicada | Entrada adversarial no fuzz e no contrato, sem superfície de modelo próprio | `python scripts/fuzz_check.py` | job qualidade |
| API e servidor | N/A por superfície inexistente: sem servidor, sem rota, sem conta | leitura da árvore | produto local e estático |
| Banco e migração | N/A por superfície inexistente: carteira fica no navegador e no CSV local | leitura da árvore | sem persistência própria |
| Carga de servidor | N/A por superfície inexistente: orçamento de núcleo e de peso cobre o custo local | `python scripts/perf_budget.py` | job qualidade |
| Firmware e HIL | N/A por superfície inexistente: sem hardware neste tipo | não se aplica | automação local |
| Mobile nativo e desktop empacotado | N/A por superfície inexistente: web responsiva cobre os tamanhos | `python scripts/qa_visual.py` | 3 larguras |
