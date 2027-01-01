# Especialistas e arsenal aplicado: caixa-na-virada

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| n8n-io/n8n | Automação de fluxo com entrada, regra e relatório conferível | src/automacao.py lendo CSV da carteira |
| apache/airflow | Pipeline repetível de fechamento com etapa nomeada | src/caixa_virada.py e relatório por cliente |
| Zipstack/unstract (A108) | Extração estruturada de documento para dado conferível | carteira em CSV validada em src/automacao.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos por disciplina (reauditoria 2026-12-31)

- ESP-01 Produto e requisitos: PASSA. Dor datada da virada do regime de caixa, fonte LC 214/2025 art. 517 e Resoluções CGSN 190/2026 e 196/2026 com validade 2027-02-28 em `docs/METODOLOGIA.md` e `README.md`.
- ESP-02 Arquitetura de software: PASSA. Núcleo puro em `src/caixa_virada.py`, automação CSV em `src/automacao.py` e interface fina em `assets/app.js` espelhando a mesma regra.
- ESP-03 UX e UI: PASSA. Estados carregando com skeleton e aria-busy, vazio com próxima ação e erro com correção em `assets/app.js`, exercitados por `scripts/test_estados.mjs` e `scripts/qa_visual.py`.
- ESP-04 Front-end: PASSA. Sem innerHTML, texto por textContent, `node --check assets/app.js` limpo e console silencioso cobrado por `scripts/console_check.py`.
- ESP-05 Back-end e API: N/A. Sem servidor, rota ou conta, superfície inexistente; o núcleo local em `src/` é a borda de validação.
- ESP-06 Dados e BI: PASSA. Carteira em CSV validada campo a campo em `src/automacao.py`, campo não divulgado nunca vira zero inventado e frescor executável em `scripts/quality.py`.
- ESP-07 Mobile e PWA: PASSA. Web responsiva conferida em 1440, 834 e 390 px por `scripts/qa_visual.py`, sem rolagem horizontal; aplicativo nativo N/A por superfície inexistente.
- ESP-08 Desktop: N/A. Sem aplicativo desktop empacotado, superfície inexistente; o uso em computador é a mesma vitrine responsiva.
- ESP-09 IoT e embarcados: N/A. Sem firmware nem hardware, superfície inexistente neste tipo de automação local.
- ESP-10 Cloud, DevOps e SRE: PASSA. Pages com uptime horário em `.github/workflows/uptime.yml`, security.txt publicado, actions pinadas por SHA com actions.lock e rollback exercitado por `scripts/drill_rollback.py`.
- ESP-11 Ofensiva: PASSA. Superfície mapeada em `THREAT-MODEL.md`, fuzz de 3000 entradas em `scripts/fuzz_check.py` e ZAP baseline semanal contra a vitrine com `.zap/rules.tsv`.
- ESP-12 AppSec: PASSA. CodeQL, Semgrep com SARIF, Gitleaks, TruffleHog, pip-audit, Socket e Dependabot com cooldown nos workflows, sem alerta silenciado.
- ESP-13 LGPD e IA Aplicada: PASSA. Nenhum dado pessoal coletado, carteira só no navegador e no CSV local, `PRIVACY.md` declara o recorte e incidente com dado pessoal tem avaliação registrada em `INCIDENT-RESPONSE.md`.
- ESP-14 QA: PASSA. Matriz por camada em `docs/MATRIZ-TESTES.md` com comando real por camada, 8 testes unitários e de contrato verdes e mutante dirigido morto.
- ESP-15 Performance: PASSA. Orçamento medido por `scripts/perf_budget.py`: núcleo abaixo de 50 ms por chamada e vitrine abaixo de 300 KB, conferido no CI.
- ESP-16 Acessibilidade: PASSA. axe-core sem violação critical ou serious nas 3 larguras, rótulos conferidos, foco visível e bloco de cores forçadas com cores do sistema em `assets/style.css`.
- ESP-17 Código limpo: PASSA. Ruff e mypy no CI, nenhum arquivo de código acima de 800 linhas e pre-commit com hooks reais em `.pre-commit-config.yaml`.
- ESP-18 Documentação e DX: PASSA. README com como usar verdadeiro, `docs/METODOLOGIA.md`, `docs/MATRIZ-TESTES.md` e `docs/RUNBOOK.md` específicos do fechamento de dezembro.
- ESP-19 Release e supply chain: PASSA. SBOM CycloneDX, Scorecard, actions.lock cobrindo todos os workflows e dependências vigiadas por Dependabot e Socket.
- ESP-20 Observabilidade: PASSA. Sonda horária de uptime com issue de alerta, console silencioso como gate e frescor que falha alto ao vencer, sem telemetria de cliente.
- ESP-21 Dados, ML e IA Aplicada: N/A. Sem modelo, dataset de treino ou inferência, superfície inexistente; a automação é regra determinística auditável em `src/caixa_virada.py`.
